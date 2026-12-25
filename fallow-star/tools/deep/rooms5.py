"""The House Underneath: the Back Garden. rooms5.py [NAME] [look]. x across, -y is the front, z up; a thing stands on z=0"""
from roomkit import *
from sculpt import noise
SP[0]=700
GP='paint#3f6a52@s1'; WS='concrete#b8b0a0@s2'; LEAF='PLAIN_4a6a34_.7_0'; LEAF2='PLAIN_33502a_.7_0'; IR='castiron@s1'
# ================================================================ the way out: a door, from the other side
L('bdoor'); p=P('DOOR') # opening 19.2 wide, 17 high, is the cat's. The wall behind has the same hole
DW,DH=48,92
def leafd(y0,y1,m): # the door leaf with the cat's hole left out
    [p.box(c,d,m,.12,1) for c,d in(((-DW/4-4.9,(y0+y1)/2,8.6),(DW/2-9.8,y1-y0,17.2)),((DW/4+4.9,(y0+y1)/2,8.6),(DW/2-9.8,y1-y0,17.2)),((0,(y0+y1)/2,(DH+17.2)/2),(DW,y1-y0,DH-17.2)))]
leafd(-1.2,1.0,GP)
for x0,x1,z0,z1 in((-20,-3,24,48),(3,20,24,48)): rail(p,[(x0,z0),(x1,z0),(x1,z1),(x0,z1)],[(0,1.1),(0,2.0),(1.2,2.2),(2.0,1.1)],'paint#345a45@s1')
for i in range(3):
    for j in range(2): x,z=-13+13*i,60+13.5*j; p.box((x,-1.3,z),(11,.4,11.6),'EMIT_ffcf8a_1.1' if (i,j)!=(1,1) else 'EMIT_ffcf8a_.5',0,1); rail(p,[(x-5.6,z-6),(x+5.6,z-6),(x+5.6,z+6),(x-5.6,z+6)],[(-.4,1.2),(-.4,2.2),(.6,2.3),(.9,1.2)],GP)
p.lathe([(0,0),(1.6,0),(1.3,1.4),(2.4,2.6),(2.6,4.2),(0,5)],BR,22,'y',c=(18.6,-1.4,53),rot=(pi,0,0)); p.box((18.6,-1.5,46),(2.6,.6,5),BR,.3,2); p.lathe([(0,0),(.7,0)],BK,10,'y',c=(18.6,-1.85,46.6),rot=(pi,0,0),cap=False); p.box((0,-1.9,53),(15,.9,3.0),BR,.4,2); word(p,'LETTERS OUT',(0,-2.4,53),12,1.6)
for s in(-1,1): p.box((s*(DW/2+4),-.6,DH/2+1),(8,5.4,DH+2),'paint#d8d0b8@s1',.4,2); 
p.box((0,-.8,DH+5),(DW+20,6.4,8),'paint#d8d0b8@s1',.5,2); p.box((0,-3.2,DH+10.4),(DW+26,12,2.4),'slate@s1',.4,2); rail(p,[(-9.8,.2),(9.8,.2),(9.8,17.2),(-9.8,17.2)],[(0,1.0),(0,2.4),(1.6,2.4),(1.8,1.0)],BR)
[(p.box((s*24,-6,DH-8),(1.4,10,1.4),WDK),p.tube([(s*24,-1,DH-24),(s*24,-6,DH-18),(s*24,-10.6,DH-9)],1.0,WDK,8,smoothn=3)) for s in(-1,1)]; word(p,'HOME',(0,-4.2,DH+5),20,4.4)
for s in(-1,1): # two lanterns
    with p.at(s*37,-4,58): p.tube([(0,4,8),(0,1,11),(0,0,9)],.5,IR,7,smoothn=3); p.lathe([(0,9.2),(.6,8.8),(3.4,6.4),(3.6,5.8)],IR,6,cap=False); p.lathe([(2.6,5.8),(2.0,-1)],'GLASS_clear',6,cap=False); [p.tube([(2.6*math.cos(a),2.6*math.sin(a),5.8),(2.0*math.cos(a),2.0*math.sin(a),-1)],.18,IR,4) for a in np.linspace(0,2*pi,7)[:-1]]; p.lathe([(0,-1.8),(2.2,-1),(2.2,-.8),(0,-.8)],IR,6); p.lathe([(0,0),(.9,1.4),(.6,3),(0,4.4)],'EMIT_ffca80_6',10)
L('steps'); p=P('STEP'); [p.box((0,-8-6*i,1.2-1.1*i),(74-0*i+8*i,7,2.4),WS,.35,2) for i in range(2)]; p.box((0,-9,2.5),(22,9,.5),'coir@s1',.1); word(p,'WIPE THEM~',(0,-9,2.82),17,3.4,'z')
f=0
L('flap'); p=P('A_flap',(0,0,16.6)); p.box((0,0,-8.2),(18.6,.8,16.0),'PLAIN_c8b89a_.4_0',.3,2); p.tube([(-9.4,0,0),(9.4,0,0)],.45,BR,8); rail(p,[(-8,-15),(8,-15),(8,-1.4),(-8,-1.4)],[(0,.4),(0,.8),(.9,.8),(.9,.4)],GP); p.grid(lambda u,v:((u-.5)*12,-.62,-8+(v-.5)*5.4),1,1,'DECAL_YOU~',uvfn=lambda u,v:(.5+(u-.5)*.27,.53+(v-.5)*.62)); p.grid(lambda u,v:((.5-u)*12,.62,-8+(v-.5)*5.4),1,1,'DECAL_OUT~',uvfn=lambda u,v:(.5+(u-.5)*.27,.53+(v-.5)*.62))
# iron and stone
L('lamppost'); p=P('POST'); p.lathe([(0,0),(3.4,0),(3.4,1.4),(2.4,2.2),(1.9,7),(1.2,9),(1.0,22),(1.5,23),(.9,24),(.75,37),(1.4,38),(0,38.4)],GP,16); [p.lathe([(1.0,0),(1.3,.4),(1.0,.8)],GP,14,c=(0,0,z),cap=False) for z in(12,17,30)]; p.tube([(-3.4,0,34.4),(3.4,0,34.4)],.35,GP,6); [p.lathe([(0,-.6),(.6,0),(0,.6)],GP,8,c=(s*3.6,0,34.4)) for s in(-1,1)]
with p.at(0,0,38.4): p.lathe([(0,0),(1.8,0),(3.6,8),(0,8)],'EMIT_ffcf86_1.8',6); [p.tube([(1.9*math.cos(a),1.9*math.sin(a),0),(3.8*math.cos(a),3.8*math.sin(a),8)],.22,GP,4) for a in np.linspace(0,2*pi,7)[:-1]]; p.lathe([(4.4,8),(4.2,8.8),(1.6,12),(.8,13),(1.1,14),(0,15.6)],GP,6)
L('bench'); p=P('BENCH')
for s in(-1,1): p.tube([(s*17,-6,0),(s*17,-6,6),(s*17,-5,10),(s*17,-7.4,14),(s*17,-4,16.6),(s*17,2,15.4),(s*17,4.4,12)],.7,IR,8,smoothn=4); p.tube([(s*17,6.6,0),(s*17,4.4,9),(s*17,5.4,18),(s*17,8.4,26)],.8,IR,8,smoothn=4); p.tube([(s*17,-6,8.6),(s*17,4.6,8.2)],.6,IR,6); p.tube([(s*17,-1+3*(1-t)*math.cos(t*8),4.4+3*(1-t)*math.sin(t*8)) for t in np.linspace(0,1,22)],.3,IR,5)
[p.box((0,-5+i*2.5,9.3-.1*i),(37,2.0,.8),GP,.2,2) for i in range(5)]; [p.box((0,5.2+i*.9,14+i*3.4),(37,.8,2.6),GP,.2,2,rot=(-.25,0,0)) for i in range(4)]; p.box((0,5.2+1.35-.9,19.0),(9,.3,2.0),BR,.06,1,rot=(-.25,0,0)); 
with p.at(0,5.42,19,rx=-.25): word(p,'IN MEMORY OF YOU',(0,0,0),8.4,1.2)
L('sundial'); p=P('DIAL'); p.lathe([(0,0),(7,0),(7,1.6),(5,2.4),(4,3.6),(3.2,6),(2.8,10),(3.4,15),(4.4,17),(6.4,18),(6.4,19),(0,19)],WS,28); p.lathe([(0,19),(5.6,19),(5.6,19.4),(0,19.4)],BR,34); [p.box((4.6*math.cos(a),4.6*math.sin(a),19.45),(1.1,.16,.06),BK,0,1,rot=(0,0,a)) for a in np.linspace(0,2*pi,24)[:-1]]; p.poly([(0,0),(4.6,0),(0,4.2)],BR,.3,'x'); [None]; 
with p.at(-2.4,0,19.4): p.poly([(0,0),(5,0),(5,4.6)],BR,.3,'y')
word(p,'IT IS LATER THAN THAT~',(0,-2.8,19.44),7.6,.8,'z'); s_=P('A_shadow',(0,0,19.46)); s_.poly([(-.25,0),(.25,0),(.05,5.2),(-.05,5.2)],'PLAIN_0c0a08_.9_0',.02,'z')
# people of a sort. They look the other way until you do
def gnome(nm,hat,coat_,pose):
    L(nm); p=P('GNOME'); sit=pose=='sit'; sl=pose=='sleep'
    def bd(x,y,z):
        a=np.abs(x); 
        if sit or pose=='fish': d=ell(x,y,z,(0,.4,4.2),(3.0,2.6,3.6)); d=smin(d,sg(a,y,z,(1.5,-.6,1.6),(1.9,-4.0,1.5),1.25,.95),.8); d=smin(d,ell(a,y,z,(2.0,-4.8,1.2),(1.0,1.2,1.7)),.3)
        else: d=ell(x,y,z,(0,0,5.0),(3.0,2.5,3.6)); d=smin(d,sg(a,y,z,(1.3,0,3),(1.5,-.1,.6),1.2,1.0),.6); d=smin(d,ell(a,y,z,(1.5,-1.0,.6),(1.1,1.9,.8)),.4)
        h=np.array([[2.8,.2,7.2],[3.3,-2.2,5.0],[.6,-3.4,4.8]]) if pose!='wave' else np.array([[2.8,.2,7.2],[4.4,-.6,9.4],[4.8,-1.0,12.2]]); d=smin(d,sg(np.where(x>0,x,-x) if pose!='wave' else x,y,z,h[0],h[1],1.0,.85),.5); d=smin(d,sg(np.where(x>0,x,-x) if pose!='wave' else x,y,z,h[1],h[2],.85,.7),.3)
        if pose=='wave': d=smin(d,sg(-x,y,z,(2.8,.2,7.2),(3.4,-1.0,4.2),1.0,.8),.5)
        return smax(d,-z,.3)
    flesh(p,bd,(-7,-8,-.2),(7,5,14),.32,coat_,6000,mfn=lambda c,n:'slip#2a2420@s0' if c[2]<1.9 and c[1]<-(3.6 if sit or pose=='fish' else .4) else 'slip#e0b090@s0' if (pose!='wave' and c[1]<-3.0 and abs(c[0])<1.6 and 3.9<c[2]<5.8) or (pose=='wave' and c[2]>11.4 and c[0]>3) else 'slip#4a5a3a@s0' if c[2]<3.4 else coat_); p.lathe([(2.95,3.6),(3.1,3.9),(3.1,4.4),(2.95,4.7)],'PLAIN_2a1c12_.4_0',24,c=(0,.3 if sit or pose=='fish' else 0,0),cap=False); p.box((0,-2.9 if not(sit or pose=='fish') else -2.4,4.2),(1.4,.5,1.2),GD,.1)
    h=P('A_head',(0,0,8.0),(0.3 if sl else 0,0,0)); flesh(h,lambda x,y,z:(lambda a,by:smin(smin(smin(ell(x,y,z,(0,0,2),(2.3,2.2,2.4)),ell(x,y,z,(0,-2.3,1.8),(.72,.8,.66)),.2),ell(a,y,z,(2.3,.1,1.8),(.5,.5,.8)),.2),smax(by+.16*np.sin(x*4+np.sin(z*2)*1.5),y-.6,.3),.25))(np.abs(x),ell(x,y,z,(0,-1.0,-1.4),(2.2,1.5,3.3))),(-4,-4,-6),(4,3.6,5),.22,'slip#e0b090@s0',6000,mfn=lambda c,n:'slip#ece8e0@s0' if (c[2]<1.2 and c[1]<.5 and not(abs(c[0])<.9 and c[2]>.5 and c[1]<-2.2)) or (abs(c[0])>.3 and 2.75<c[2]<3.15 and c[1]<-1.2) else 'slip#d88a70@s0' if c[1]<-2.4 and c[2]>1.2 else 'slip#e0b090@s0')
    for s in(-1,1): (h.lathe([(0,0),(.32,.05),(0,.16)],'PLAIN_1a1410_.05_0',10,'y',c=(s*.85,-1.98,2.45),rot=(pi,0,0)) if not sl else h.tube([(s*.5,-2.08,2.4),(s*.85,-2.12,2.25),(s*1.2,-1.98,2.4)],.07,BK,4))
    h.grid(lambda u,v:(lambda a,q:(q*math.cos(a)+(.9*v**3 if not sl else 2.6*v**2),q*math.sin(a)+.3*v,3.2+7.0*v-(2.8*v**3 if sl else 0)))(u*2*pi,(2.55+.25*(v<.06))*(1-v)**.85+.08),26,14,hat,closed_u=True); h.lathe([(2.5,3.0),(2.85,3.1),(2.85,3.6),(2.5,3.9)],hat,26,cap=False)
    if pose=='fish': p.tube([(.4,-3.6,5.0),(1.6,-9,11),(3.0,-15,17)],.18,WD2,6,smoothn=3); p.tube([(3.0,-15,17),(3.1,-15.4,9),(3.0,-15.4,.4)],.05,'PLAIN_e8e8e8_.4_0',3); p.lathe([(0,-.5),(.6,0),(0,.7)],'PLAIN_c82a20_.3_0',10,c=(3.0,-15.4,.4))
    if pose=='stand': [p.tube([(0,-3.8,0),(0,-3.8,11)],.3,WD2,7),p.box((0,-3.8,12.4),(2.6,.3,3.4),ST,.1),p.tube([(-1,-3.8,-.0),(1,-3.8,0)],.2,WD2,5)]
    if sit: p.lathe([(0,0),(3.2,0),(3.0,1.6),(2.6,2.2),(0,2.4)],'slip#b8302a@s0',18,c=(0,1.0,-.2))
gnome('gnome_a','slip#b8302a@s0','slip#2f5490@s0','stand'); gnome('gnome_b','slip#3f7a4e@s0','slip#a87a2a@s0','fish'); gnome('gnome_c','slip#2f5490@s0','slip#8a3a3a@s0','sit'); gnome('gnome_d','slip#d8a030@s0','slip#3a6a5a@s0','wave'); gnome('gnome_e','slip#7a3a7a@s0','slip#5a6a7a@s0','sleep')
# the tree. Nothing has grown on it but lamps
L('tree'); p=P('TREE'); r=random.Random(23); BKM='bark@s1'; tips=[]
def bough(a,d,r0,l,n):
    pts=[V(a)]; dd=V(d).normalized(); k=5
    for i in range(k): dd=(dd+V((r.uniform(-.30,.30),r.uniform(-.30,.30),r.uniform(-.10,.24)))*(1 if n<4 else .5)).normalized(); pts.append(pts[-1]+dd*l/k)
    p._sweep([(q,r0*(1-.42*i/k)) for i,q in enumerate(pts)],BKM,[4,5,7,10,16][n],True,Matrix.Identity(4),True)
    if n==0: tips.append(pts[-1]); return
    m=r.choice((2,3)) if n<4 else 5
    for i in range(m): a_=i*2*pi/m+r.uniform(-.5,.5); s1=dd.cross(V((.3,.2,1))).normalized(); s2=s1.cross(dd); sp=r.uniform(.5,.95) if n<4 else .8; q=pts[-1] if i<2 or n>3 else pts[-2]; bough(q,dd+(s1*math.cos(a_)+s2*math.sin(a_))*sp*1.1,r0*.56*r.uniform(.85,1.1),l*r.uniform(.62,.82),n-1)
p.grid(lambda u,v:(lambda a,q:(q*math.cos(a),q*math.sin(a),26*v-1.5))(u*2*pi,(7.2+9*math.exp(-v*6.5)*(1+.55*math.sin(u*2*pi*5+1)))*(1+.07*math.sin(u*2*pi*5+v*2))),40,12,BKM,closed_u=True); bough((0,0,20),(.12,.05,1),6.9,26,4)
[p.tube([(8*math.cos(a),8*math.sin(a),3),(15*math.cos(a+.1),15*math.sin(a+.1),1.6),(24*math.cos(a+.3),24*math.sin(a+.3),.2),(32*math.cos(a+.4),32*math.sin(a+.4),-1.4)],2.2,BKM,8,smoothn=3) for a in np.linspace(0,2*pi,8)[:-1]]
p.lathe([(0,0),(5.6,0)],'PLAIN_140d08_.95_0',20,'y',c=(0,-7.6,15),rot=(pi,0,0),cap=False); p.torus((0,-7.3,15),5.6,1.0,BKM,22,7,'y'); p.box((3.4,-8.0,13),(.4,.4,6),BR); p.grid(lambda u,v:(-3.6+7.2*u,-7.75,10.4+5.0*v*(1)),1,1,WR); p.lathe([(0,0),(.4,0),(0,.6)],BR,8,'y',c=(2.2,-7.8,13),rot=(pi,0,0)); word(p,'23B',(0,-7.85,14.2),3,1.2)
r2=random.Random(5); low=[t for t in tips]; r2.shuffle(low); print('TREE',len(tips),'tips',max(t.z for t in tips),max(math.hypot(t.x,t.y) for t in tips))
for i,t in enumerate(low[:46]): l=r2.uniform(3,16); q=t+V((0,0,-l)); p.tube([t,q+V((0,0,2.6))],.09,'hemp#b8a070@s0',3); p.lathe([(0,2.6),(.8,2.4),(1.0,2.0),(0,2.0)],BR,8,c=q); p.lathe([(1.0,2.0),(2.0,.8),(2.2,-.4),(1.6,-1.7),(.7,-2.3)],['EMIT_ffb060_1.7','EMIT_ff8a4a_1.5','EMIT_ffd890_1.8','EMIT_e85a3a_1.4'][i%4],10,c=q,cap=False); p.lathe([(0,-2.8),(.8,-2.5),(.7,-2.2)],BR,8,c=q,cap=False)
L('swing'); p=P('A_swing',(0,0,46)); [p.tube([(s*6.4,0,0),(s*6.0,0,-41)],.4,'hemp#b8a070@s1',7) for s in(-1,1)]; p.box((0,0,-41.4),(16,6,1.2),WD2,.3,2)
# what is clipped is clipped into shapes
def topi(nm,f,lo,hi,h):
    """a clipped bush: the solid of it, and leaves standing off it by how much of it there is"""
    L(nm); p=P('HEDGE'); flesh(p,lambda x,y,z:f(x,y,z)+.55*noise(x,y,z,.36)+.35*noise(x,y,z,.95,3),lo,hi,h,'felt#4a6a34@s1',5000)
    r=random.Random(len(nm)); p.bm.normal_update(); p.bm.faces.ensure_lookup_table(); fs=[(f_.calc_center_median(),f_.normal.copy(),f_.calc_area()) for f_ in p.bm.faces]; cw=list(__import__('itertools').accumulate(q_[2] for q_ in fs)); nl_=int(min(3400,max(1300,cw[-1]*1.5)))
    for i in range(nl_):
        q,n,_=r.choices(fs,cum_weights=cw)[0]; a=r.uniform(0,6.28); t=n.cross(V((math.cos(a),math.sin(a),.31))).normalized(); b=n.cross(t); k=r.uniform(.8,1.5); m=(LEAF,LEAF2,'PLAIN_5a7a3c_.7_0')[i%3]; o=q+n*.12; tip=o+(t*.7+n*.75).normalized()*k; e=n*k*.3+t*k*.35
        face4(p,(o,o+b*k*.34+e,tip,o-b*k*.34+e),m); face4(p,(o,o-b*k*.34+e,tip,o+b*k*.34+e),m)
topi('topi_hen',lambda x,y,z:smin(smin(smin(ell(x,y,z,(0,3,16),(9.5,14,9.5)),sg(x,y,z,(0,-7,18),(0,-10,29),5.2,3.6),3),smin(ell(x,y,z,(0,-11,31),(4.2,4.6,4.4)),sg(x,y,z,(0,-14.6,30.6),(0,-19,29.6),1.7,.5),.8),1.5),smin(sg(x,y,z,(0,13,19),(0,20,31),5.2,3.0),sg(x,y,z,(0,0,8),(0,0,-1),5.4,6.4),3),3),(-12,-21,-1),(12,25,38),1.0)
topi('topi_hand',lambda x,y,z:smin(smin(np.sqrt(np.maximum(np.abs(x)-6.6,0)**2+np.maximum(np.abs(y)-1.2,0)**2+np.maximum(np.abs(z-18)-5.6,0)**2)-3.6,sg(x,y,z,(0,0,14),(0,0,-1),5.2,6.4),3),np.minimum.reduce([sg(x,y,z,(-8,0,25),(-10.4,-1,35),2.6,2.1),sg(x,y,z,(-2.8,0,26),(-3.4,-1,40),2.7,2.2),sg(x,y,z,(2.8,0,26),(3.4,-1,39),2.7,2.2),sg(x,y,z,(8,0,25),(10,-3,31),2.6,2.2),sg(x,y,z,(9,0,15),(17,-2.6,22),3.0,2.3)]),1.4),(-15,-8,-1),(21,8,44),1.0)
topi('topi_chair',lambda x,y,z:(lambda a:smin(smin(np.sqrt(np.maximum(a-8,0)**2+np.maximum(np.abs(y)-8,0)**2+np.maximum(np.abs(z-15)-.8,0)**2)-2,np.sqrt(np.maximum(a-7.4,0)**2+np.maximum(np.abs(y-9)-.6,0)**2+np.maximum(np.abs(z-28)-12,0)**2)-2,1.4),sg(a,np.abs(y),z,(8,8,14),(8.6,8.6,-1),2.2,2.6),1.4))(np.abs(x)),(-13,-13,-1),(13,13,44),1.0)
topi('topi_egg',lambda x,y,z:smin(ell(x,y,z,(0,0,20),(9.4,9.4,13)),sg(x,y,z,(0,0,8),(0,0,-1),4,5.4),2),(-12,-12,-1),(12,12,35),1.0)
topi('topi_spiral',lambda x,y,z:(lambda a,r_:smin(r_-3.0,np.sqrt((r_-(9.6-.21*z))**2+(((z*.115-a/(2*pi))+.5)%1-.5)**2*52)-3.1,1.2))(np.arctan2(y,x),np.sqrt(x*x+y*y))+np.maximum(0,z-44)*1.0,(-14,-14,-1),(14,14,48),1.0)
# roses over a way in
L('arch'); p=P('ARCH'); r=random.Random(9)
for y in(-4,4):
    for s in(-1,1): p.box((s*15,y,17),(1.4,1.4,34),'paint#d8d0b8@s2',.15)
    p.tube([(15*math.cos(a),y,34+11*math.sin(a)) for a in np.linspace(0,pi,18)],.8,'paint#d8d0b8@s2',7)
[p.tube([(15*math.cos(a),-4.6,34+11*math.sin(a)),(15*math.cos(a),4.6,34+11*math.sin(a))],.45,'paint#d8d0b8@s2',5) for a in np.linspace(.1,pi-.1,12)]; [p.box((s*15,0,z),(.6,8,.6),'paint#d8d0b8@s2') for s in(-1,1) for z in np.linspace(4,32,8)]
ap=lambda t:(15.6*(1 if t<.38 else math.cos((t-.38)/.24*pi) if t<.62 else -1),34*(t/.38) if t<.38 else 34+11.6*math.sin((t-.38)/.24*pi) if t<.62 else 34*((1-t)/.38))
[p.tube([(ap(t)[0]+1.2*math.sin(t*23+k),4.4*math.sin(t*(17+k*3)+k*2),ap(t)[1]+.4) for t in np.linspace(.0,1,46)],.35,'bark#5a4a30@s0',5) for k in range(4)]
for i in range(620): t=r.random(); x,z=ap(t); q=V((x+r.gauss(0,1.6),r.uniform(-6,6),max(.6,z+r.gauss(0,1.6)))); a,b,c=r.uniform(0,6.28),r.uniform(-1,1),r.uniform(.9,1.9); u_=V((math.cos(a),math.sin(a),b*.6)).normalized(); w_=u_.cross(V((r.uniform(-1,1),r.uniform(-1,1),1))).normalized(); m=LEAF if i%3 else LEAF2; [face4(p,o,m) for o in((q-u_*c,q-w_*c*.45,q+u_*c,q+w_*c*.45),(q-u_*c,q+w_*c*.45,q+u_*c,q-w_*c*.45))]
def rose(p,c,k,m):
    for j in range(3): p.grid(lambda u,v:(lambda a,q:(c[0]+q*math.cos(a),c[1]+q*math.sin(a),c[2]+k*(.9*v**.8*(1.15-.35*j)+.12*math.sin(a*(5-j)+j))))(u*2*pi+j*.7,k*(.25+.28*j+.62*v**1.4*(.5+.3*j))),12,3,m,closed_u=True,flip=True)
for i in range(46): t=r.random(); x,z=ap(t); a=r.uniform(-1,1); d=1 if x>=0 else -1; rose(p,(x+r.uniform(.4,2.2)*d*(.3 if .38<t<.62 else 1),r.choice((-1,1))*r.uniform(3.4,6.4),z+r.uniform(-1,1.6)+(1.6 if .38<t<.62 else 0)),r.uniform(1.0,1.7),['PLAIN_b82a3a_.6_0','PLAIN_e8b0a8_.6_0','PLAIN_f0e4cc_.6_0','PLAIN_8a1c2c_.6_0'][i%4])
# the pond's own furniture
L('lily'); p=P('PAD'); r=random.Random(4)
for i,(x,y,k) in enumerate(((0,0,9),(13,7,6.4),(-10,11,7),(8,-12,5.4),(-13,-6,4.6))): a0=r.uniform(0,6.28); p.grid(lambda u,v:(lambda a,q:(x+q*math.cos(a),y+q*math.sin(a),.25+.7*max(0,v-.88)*8*(1+.2*math.sin(a*7))+.12*abs(math.sin(a*9))*v))(a0+.16+u*(2*pi-.32),k*v*(1+.02*math.sin(u*40))),36,6,'PLAIN_3f6a3a_.35_0'); p.grid(lambda u,v:(lambda a,q:(x+q*math.cos(a),y+q*math.sin(a),.1+.7*max(0,v-.88)*8))(a0+.16+u*(2*pi-.32),k*v),36,6,'PLAIN_7a3a4a_.5_0',flip=True)
for (x,y,k,m) in((0,1,3.6,'PLAIN_f0e0e4_.4_0'),(13,8,2.6,'PLAIN_e8b8c8_.4_0')):
    for j,(n_,o,l) in enumerate(((10,.35,1.),(8,.75,.86),(6,1.1,.66))):
        for i in range(n_): a=i*2*pi/n_+j*.4; [p.grid(lambda u,v:(lambda s,w:(x+(s*math.cos(o)*math.cos(a)-w*math.sin(a)),y+(s*math.cos(o)*math.sin(a)+w*math.cos(a)),.5+s*math.sin(o)+.25*w*w/k+.25*s*v))(k*l*v,(2*u-1)*k*.26*math.sin(min(1,v*1.02)*pi*.92+.1)),3,5,m,flip=f_) for f_ in(False,True)]
    p.lathe([(0,0),(k*.2,.2),(k*.16,k*.3),(0,k*.36)],'EMIT_ffd060_1.2',12,c=(x,y,.8))
L('bridge'); p=P('BRIDGE'); BL=44; bz=lambda t:7.5*math.sin(t*pi); [p.box((0,(t-.5)*BL,bz(t)+.2),(15,1.55,.7),'paint#8a3428@s1',.1,1,rot=(math.atan(7.5*pi*math.cos(t*pi)/BL),0,0)) for t in np.linspace(.02,.98,26)]
for s in(-1,1): p.tube([(s*7.6,(t-.5)*BL,bz(t)+8.6+1.2*(abs(2*t-1))**6*0) for t in np.linspace(0,1,17)],.6,'paint#8a3428@s1',7); p.tube([(s*7.6,(t-.5)*BL,bz(t)-.8) for t in np.linspace(0,1,17)],.9,'paint#6a281e@s1',6); [p.box((s*7.6,(t-.5)*BL,bz(t)+4),(1.0,1.0,9.6),'paint#8a3428@s1',.1) for t in np.linspace(0,1,7)]; [p.tube([(s*7.6,(t-.5)*BL,bz(t)+1),(s*7.6,(t+1/6-.5)*BL,bz(t+1/6)+8)],.25,'paint#8a3428@s1',5) for t in np.linspace(0,5/6,6)]
# what has been left out
L('can'); p=P('CAN'); ZN='steel#a8b0b0@s1'; p.lathe([(0,0),(6.4,0),(6.8,.5),(6.6,1),(6.4,13),(6.8,13.6),(6.4,14)],ZN,34,cap=False); p.lathe([(0,.8),(6.2,.8),(6.2,12)],DK,28,cap=False); p.lathe([(0,10.6),(6.3,10.6)],'PLAIN_1a2a2a_.03_0',26,cap=False); p.tube([(-6,0,3),(-11,0,8),(-16,0,16.4)],1.0,ZN,10,smoothn=3); p.lathe([(1.0,0),(3.2,2.2),(0,2.8)],ZN,20,c=(-16,0,16),rot=(0,-.7,0)); p.tube([(6.4,0,3),(11.4,0,7),(10.6,0,15),(5.6,0,19),(0,0,19.6),(-5.6,0,14)],.7,ZN,8,smoothn=4); p.tube([(-6.4,0,12),(-10.8,0,9.4)],.4,ZN,6)
L('barrow'); p=P('BARROW'); p.grid(lambda u,v:(lambda a:((9+3.4*v)*math.copysign(min(1,abs(math.cos(a))*1.3),math.cos(a)),(11+5.0*v+(2.4*v if math.sin(a)<0 else 0))*math.copysign(min(1,abs(math.sin(a))*1.3),math.sin(a)),8+9*v))(u*2*pi),32,5,GP,closed_u=True); p.grid(lambda u,v:(lambda a:((8.8+3.4*v)*math.copysign(min(1,abs(math.cos(a))*1.3),math.cos(a)),(10.8+5.0*v+(2.4*v if math.sin(a)<0 else 0))*math.copysign(min(1,abs(math.sin(a))*1.3),math.sin(a)),8.2+9*v))(u*2*pi),32,5,DK,closed_u=True,flip=True); p.box((0,0,8),(17,21,.6),GP); p.torus((0,-19,5.4),4.6,.9,BK,26,8,'x'); p.lathe([(0,-1.4),(1.2,-1.2),(1.2,1.2),(0,1.4)],ST,12,'x',c=(0,-19,5.4)); [p.tube([(0,-19,5.4),(0,-19+4.6*math.cos(a),5.4+4.6*math.sin(a))],.25,ST,5) for a in np.linspace(0,2*pi,9)[:-1]]; [p.tube([(s*1.6,-19,5.4),(s*7,-6,7),(s*9,12,9.6),(s*9.4,30,12)],.75,WD2,8,smoothn=3) or p.tube([(s*8.6,8,9),(s*9.4,11,.2)],.7,IR,6) for s in(-1,1)]
r=random.Random(6); p.grid(lambda u,v:((u-.5)*20,(v-.5)*26-1,14.4+3.0*math.sin(u*pi)*math.sin(v*pi)+.9*nz(u*20,v*26,0,.22)),12,14,'dirt#5a4430@s0' if 'dirt' in TILE else 'coir#4a3626@s0'); [(lambda x,y:(p.tube([(x,y,16),(x+R(-1,1),y+R(-1,1),21)],.3,LEAF2,5),[p.lathe([(0,0),(1.0,.4),(1.2,1.6),(.8,2.4)],m,8,c=(x,y,21),cap=False) for m in(r.choice(('PLAIN_d8a030_.5_0','PLAIN_b83a4a_.5_0','PLAIN_e8e0d0_.5_0')),)]))(r.uniform(-7,7),r.uniform(-10,8)) for _ in range(14)]
L('spade'); p=P('SPADE'); p.grid(lambda u,v:((u-.5)*7*(1-.25*(v>.8)*(v-.8)*5),-.5-.6*math.cos((u-.5)*3),8-12*v),8,8,ST); p.grid(lambda u,v:((u-.5)*7*(1-.25*(v>.8)*(v-.8)*5),-.2-.6*math.cos((u-.5)*3),8-12*v),8,8,ST,flip=True); p.tube([(0,-.4,6),(0,0,30)],.8,WD2,10); p.torus((0,0,32.6),2.6,.6,WD2,18,7,'y'); p.rot=(.18,.1,0)
L('birdbath'); p=P('BATH'); p.lathe([(0,0),(6,0),(6,1.4),(3.4,2.4),(2.4,5),(2.2,11),(3,13),(4,14),(10,16.4),(12,18.4),(11.4,18.8),(9,17.2),(0,16.2)],WS,34); p.lathe([(0,18.0),(10.6,18.0)],'PLAIN_16282a_.02_0',30,cap=False); word(p,'DEEP',(0,-9.4,15.7),6,1.4)
L('plinth'); p=P('PLINTH'); p.box((0,0,1.2),(17,17,2.4),WS,.3,2); p.box((0,0,6),(14,14,7.6),WS,.3,2); p.box((0,0,10.4),(16.4,16.4,1.4),WS,.3,2); p.box((0,-7.1,6),(9,.4,3.6),BR,.1); word(p,'VISITOR',(0,-7.34,6.6),7.4,1.5); word(p,'ERECTED BY THOSE WHO MADE IT THIS FAR',(0,-7.34,5.1),8,.7)
L('shed'); p=P('SHED'); SW,SD,SH=44,32,34; OKW='planks#8a7a5a@s2'
for i in range(11): z=1+i*3.1; [p.box((0,s*SD/2,z+1.6),(SW,.9,3.3),OKW,.05,1,rot=(s*.07,0,0)) if not(s<0 and z<27) else [p.box((x,s*SD/2,z+1.6),(w,.9,3.3),OKW,.05,1,rot=(s*.07,0,0)) for x,w in((-19.4,5.2),(11,22))] for s in(-1,1)]; [p.box((s*SW/2,0,z+1.6),(.9,SD,3.3),OKW,.05,1,rot=(0,-s*.07,0)) for s in(-1,1)]
[p.poly([(-SD/2,SH),(SD/2,SH),(0,SH+13)],OKW,.8,'x') for s in(-1,)] if False else [p.grid(lambda u,v:(s*SW/2,(u-.5)*SD*(1-v),SH+13*v),1,6,OKW,flip=s<0) for s in(-1,1)]; [p.grid(lambda u,v:((u-.5)*(SW+6),s*(SD/2+3)*(1-v),SH-2.2+15.6*v),8,8,'felt#2a2c2a@s2',flip=s>0) for s in(-1,1)]; [p.grid(lambda u,v:((u-.5)*(SW+6),s*(SD/2+3)*(1-v),SH-2.8+15.6*v),8,8,WDK,flip=s<0) for s in(-1,1)]
p.box((-9,-SD/2-.2,14),(15.4,.8,28),'planks#6a7a5a@s1',.1); [p.box((-9,-SD/2-.8,z),(14.6,.5,2),'planks#5a6a4a@s1',.1) for z in(4,24)]; p.lathe([(0,0),(.7,0),(0,.9)],BR,8,'y',c=(-3,-SD/2-.8,14),rot=(pi,0,0)); p.box((11,-SD/2-.5,19),(12,.5,10),'EMIT_ffc070_1.6'); rail(p,[(5,14),(17,14),(17,24),(5,24)],[(-.4,SD/2+.5),(-.4,SD/2+1.4),(.8,SD/2+1.4),(.8,SD/2+.5)],'paint#d8d0b8@s1'); p.box((11,-SD/2-1.1,19),(.7,.5,10),'paint#d8d0b8@s1'); p.box((11,-SD/2-1.1,19),(12,.5,.7),'paint#d8d0b8@s1'); word(p,'THE GARDENER IS OUT',(-9,-SD/2-1.1,17),12.6,1.8); p.box((-9,-SD/2-.7,17),(13.4,.4,2.8),'PLAIN_2a2622_.8_0')
L('hedgeend'); p=P('BALL'); flesh(p,lambda x,y,z:ell(x,y,z,(0,0,4.4),(5,5,5))+.4*noise(x,y,z,.5),(-6,-6,-1),(6,6,10),.6,'felt#4a6a34@s1',1800)
finish('rooms5',7,16,5.0)
