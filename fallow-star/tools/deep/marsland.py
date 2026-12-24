"""The House Underneath, furnished. Everything of the owner's is twenty-three times what it would be in a house; everything of ours is very small beside it. L_<name> holds one thing; N_... is not solid; A_... moves."""
from bigkit import *
import bigkit
WD='wood#6b4a30@s3'; WD2='wood#8a6440@s2'; WDK='wood#3a281c@s3'; CI='castiron@s3'; BS='brass@s1'; BS2='brass#c9a86a@s2'; BK='PLAIN_100d0c_.95_0'; RU='rustmetal@s3'; CO='coir@s2'; FE='felt#4c5a66@s1'; LE='leather@s3'; IVORY='slip#e6dcc4@s2'; SE='selen@s2'; EN='enamel@s2'; ENG='enamel#4c6a52@s3'; TI='tileold@s1'; NP='newsprint@s1'; DK='darkmetal'; ST='steel'; YE='paint#d9a21f'; HU='hull#dcd8cb@s2'; RB='rubber'; CP='PLAIN_a8663a_.34_1'; ROPE='canvas#b8a070@s1'
def face4(p,q,m,uv=((0,0),(1,0),(1,1),(0,1))): # one flat four-cornered sheet with its own picture
    T=p.stack[-1]; f=p.bm.faces.new([p.bm.verts.new(T@V(x)) for x in q]); f.material_index=p.mi(m); [l.__getitem__(p.uv).__setattr__('uv',u) for l,u in zip(f.loops,uv)]
def word(p,t,c,w,h,axis='y',s=1): # lettering, facing -y (or up)
    x,y,z=c
    if axis=='y': face4(p,[(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],'DECAL_'+t)
    else: face4(p,[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],'DECAL_'+t)
def flat(p,pts,y,m,th=.1): # a cut-out standing up in x and z, facing -y
    from mathutils.geometry import tessellate_polygon as tp
    T=p.stack[-1]; P=[V((a,y,b)) for a,b in pts]; vs=[p.bm.verts.new(T@q) for q in P]; mi=p.mi(m)
    for t in tp([P]):
        try: f=p.bm.faces.new([vs[i] for i in t]); f.normal_update(); (f.normal.y>0 and f.normal_flip()); f.material_index=mi
        except ValueError: pass
def smoothp(pts,k=5,closed=True): # a closed curve through points
    n=len(pts); O=[]
    for i in range(n):
        a,b,c,d=[V((*pts[(i+j)%n],0)) for j in(-1,0,1,2)]
        for j in range(k): t=j/k; q=.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3); O.append((q.x,q.y))
    return O
def rail(p,q,prof,m,closed=True): # a moulding: a profile (out, up) run round a rectangle or path in x,z facing -y
    n=len(q)
    def f(u,v):
        i=min(int(v*n),n-1); t=v*n-i; a,b,c,d=[V((*q[(i+j)%n],0)) for j in(-1,0,1,2)]; d1=(c-b).normalized(); n0=(((b-a).normalized()+d1)*.5); n1=((d1+(d-c).normalized())*.5); k0=1/max(.5,n0.length); k1=1/max(.5,n1.length); w0=V((n0.y,-n0.x,0)).normalized()*k0; w1=V((n1.y,-n1.x,0)).normalized()*k1; k=u*(len(prof)-1); j=min(int(k),len(prof)-2); g=k-j; o=prof[j][0]*(1-g)+prof[j+1][0]*g; h=prof[j][1]*(1-g)+prof[j+1][1]*g; P=(b+w0*o)*(1-t)+(c+w1*o)*t; return(P.x,-h,P.y)
    p.grid(f,(len(prof)-1)*2,n*2,m,smooth=True)
# ================================================================ the Doorstep
L('mat'); p=P('MAT')
p.grid(lambda u,v:((u-.5)*17.2,(v-.5)*11.2,(.50+.05*nz((u-.5)*17,(v-.5)*11,0,.5))*min(1,min(u,1-u)*22,min(v,1-v)*15)**.45+(-.16*math.exp(-(((u-.42)/.10)**2+((v-.45)/.3)**2))-.12*math.exp(-(((u-.63)/.08)**2+((v-.62)/.25)**2)))),64,44,CO)
for i in range(170): # the edge is bound, and has come undone at one corner
    pass
p.tube([((u*2-1)*8.7 if True else 0,-5.7,.16) for u in np.linspace(0,1,12)],.17,'rubberold#3a2f28@s3',10); p.tube([((u*2-1)*8.7,5.7,.16) for u in np.linspace(0,1,12)],.17,'rubberold#3a2f28@s3',10); [p.tube([(s*8.7,(u*2-1)*5.7,.16) for u in np.linspace(0,1,9)],.17,'rubberold#3a2f28@s3',10) for s in(-1,1)]
for i in range(260): # loose bristles along the edge
    s=i%4; x,y=[(R(-8.6,8.6),-5.6),(R(-8.6,8.6),5.6),(-8.6,R(-5.6,5.6)),(8.6,R(-5.6,5.6))][s]; a=[-pi/2,pi/2,pi,0][s]+R(-.6,.6); l=R(.3,.9); p.tube([(x,y,.3),(x+l*.5*math.cos(a),y+l*.5*math.sin(a),.36+R(0,.2)),(x+l*math.cos(a),y+l*math.sin(a),R(.02,.2))],.022,'PLAIN_8a6434_.9_0',4)
n=P('N_word'); T=n.grid(lambda u,v:((u-.5)*10.4,(v-.5)*3.4*1.,.575+.05*nz((u-.5)*10.4,(v-.5)*3.4,0,.5)),20,6,'DECAL_WIPE',uvfn=lambda u,v:(u,v))
def bottle(p,milk=1.,lift=.55,lie=False):
    pr=[(0,.10),(.62,.08),(.98,.10),(1.08,.26),(1.10,.5),(1.10,2.9),(1.04,3.25),(.84,3.75),(.62,4.15),(.52,4.5),(.52,4.72),(.64,4.78),(.67,4.92),(.64,5.06),(.55,5.10)]
    p.lathe([(r*.96-.02,z+.05) for r,z in pr if z<=5.0 and r>0],'slip#eceae0',36) if milk>=1 else p.lathe([(0,.16)]+[(r*.95,z) for r,z in pr[1:6]]+[(1.04,2.0),(0,2.02)],'slip#eceae0',36,cap=False)
    G_=P(p.name.replace('B','GLASS_b'),tuple(p.origin),tuple(p.rot)); G_.stack=[p.stack[-1].copy()]; G_.lathe(pr,'GLASS_clear',36,cap=False); [G_.torus((0,0,z),1.105,.03,'GLASS_clear',36,6) for z in(.62,2.75)]
    if milk>=1: p.lathe([(0,5.1+lift),(.40,5.06+lift),(.50,4.98+lift),(.50,4.6)],'slip#f0eee6',26,cap=False); p.lathe([(0,5.20+lift),(.30,5.19+lift),(.60,5.12+lift),(.66,5.02+lift),(.62,4.98+lift)],'foil#c8ccd0',30); [p.tube([(.30*math.cos(a),.30*math.sin(a),5.20+lift),(.60*math.cos(a),.60*math.sin(a),5.13+lift)],.012,'foil#c8ccd0',4) for a in np.linspace(0,2*pi,18)]
    for a in np.linspace(0,2*pi,13): p.tube([(1.10*math.cos(a),1.10*math.sin(a),1.0),(1.115*math.cos(a),1.115*math.sin(a),1.0+.9*abs(math.sin(a*3)))],.03,'ice#dfeaf0',5)
L('bottles')
for k,(x,y,m,l,s) in enumerate(((-3.2,.4,1,.75,1),(0.1,-.5,1,.45,1),(3.1,.7,1,1.05,1))): bottle(P(f'B{k}',(x,y,0),(0,0,k*1.3)),m,l)
p=P('B3',(7.6,-1.2,1.08),(0,pi/2,-.5)); bottle(p,.5); n=P('NOTE'); n.grid(lambda u,v:(-3.2+(u-.5)*1.5,-.75-.55*math.sin(v*2.2)*1.0,2.2+(v-.5)*2.2),6,10,'PLAIN_ddd3b4_.9_0'); n.grid(lambda u,v:(-3.2+(u-.5)*1.5,-.73-.55*math.sin(v*2.2)*1.0,2.2+(v-.5)*2.2),6,10,'PLAIN_b9ae8c_.9_0',flip=True); n.torus((-3.2,.4,2.6),1.14,.035,'canvas#b8321f',40,6)
for i in range(6): y=1.55+i*.30; n.tube([(-3.2+(-.55+j*.11+R(-.02,.02)),-.82-.545*math.sin((y-1.1)/2.2*2.2)*1.0-.012,y+.06*math.sin(j*2.3+i)*R(.5,1.2)) for j in range(11-(i*3%4))],.013,'PLAIN_2b2a3a_.7_0',4)
L('front'); p=P('FRAME') # the front door: hung on the left post, standing open into the hall. Origin on the floor at the hinge; the opening runs to +x
H_=23.0; W_=12.6
for x,w in((-1.0,1.7),(W_+1.0,1.7)): beam(p,(x,0,-.6),(x,0,H_+1.2),w,2.2,WDK,x,14)
beam(p,(-2.6,0,H_+1.1),(W_+2.6,0,H_+1.1),1.9,2.4,WDK,3,14); beam(p,(-3.0,-.4,H_+2.5),(W_+3.0,-.4,H_+2.5),.9,3.4,WDK,4,14)
d=P('A_door',(0,0,0)); LD='paint#5c1f1a@s2'
def panel(p,x0,x1,z0,z1,y0=-.62,y1=.62):
    for y,sg in((y0,-1),(y1,1)):
        p.box(((x0+x1)/2,y+sg*-.18,(z0+z1)/2),(x1-x0,.36,z1-z0),LD,.02,1); q=[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
        p.box(((x0+x1)/2,y-sg*.02,(z0+z1)/2),((x1-x0)-1.2,.30,(z1-z0)-1.2),LD,.14,2)
Zs=[(1.1,5.6),(7.3,12.2),(13.6,21.8)]; Xs=[(1.1,5.8),(6.8,11.5)]
for x0,x1 in((0,1.1),(5.8,6.8),(11.5,12.6)): d.box(((x0+x1)/2,0,11.4),(x1-x0,1.25,22.7),LD,.06,2)
for z0,z1 in((.05,1.1),(5.6,7.3),(12.2,13.6),(21.8,22.75)): d.box((6.3,0,(z0+z1)/2),(12.5,1.18,z1-z0),LD,.06,2)
[panel(d,x0-.05,x1+.05,z0-.05,z1+.05) for x0,x1 in Xs for z0,z1 in Zs]
for sg in(-1,1): d.box((6.3,sg*.66,6.45),(4.6,.12,1.35),BS,.10,2); d.box((6.3,sg*.70,6.45),(3.7,.10,.72),BK,.02,1); d.lathe([(0,.0),(.80,.0),(.84,.10),(.62,.22),(.30,.35),(.26,.80),(.50,1.05),(.78,1.35),(.82,1.65),(.60,1.92),(0,2.0)],BS,26,c=(11.7,sg*.60,10.6),rot=(sg*pi/2*1,0,0))
d.box((11.75,-.68,8.4),(.72,.10,2.0),BS,.12,2); d.cyl((11.75,-.75,8.6),.17,.06,BK,14,'y'); d.box((11.75,-.75,8.25),(.12,.06,.62),BK,.02)
for i,(t,x) in enumerate((('1',5.35),('1',6.3),('8',7.25))): word(d,t,(x,-.80,15.6),2.8,1.5) if False else None
d.torus((6.3,-1.05,15.0),1.0,.17,BS,30,10,'y'); d.lathe([(0,-.5),(.42,-.45),(.5,-.1),(.3,.25),(0,.3)],BS,18,c=(6.3,-.85,16.05)); d.lathe([(0,.0),(.34,.02),(.36,.16),(0,.24)],BS,16,'y',c=(6.3,-.88,13.95)); fl=P('A_flap',(6.3,-.78,6.82)); fl.box((0,-.02,-.37),(3.75,.10,.74),BS2,.05,2); fl.cyl((0,0,0),.07,3.8,BS,10,'x')
for z in(2.4,11.4,20.4): d.cyl((-.02,-.72,z),.22,2.2,BS,14); p.box((-.35,-.72,z),(.55,.16,2.0),BS,.03,1); d.box((.5,-.70,z),(.9,.10,2.0),BS,.03,1)
# ================================================================ the crew's lift
L('lift'); p=P('LIFT')
for sx in(-1,1): # guide rails up the shaft, in sections
    for sy in(-1,1): p.box((sx*4.7,sy*4.7,36),(.24,.24,76),ST,.03,1); [p.box((sx*4.7,sy*4.7,z),(.40,.40,.24),DK,.03,1) for z in range(3,74,6)]; p.box((sx*5.5,sy*5.5,.25),(2.0,2.0,.5),'concrete@s4',.06,2,rot=(0,0,pi/4))
for z in range(6,74,6): [p.tube([(sx*4.7,-4.7,z),(sx*4.7,4.7,z)],.05,ST,6) for sx in(-1,1)]; [p.tube([(-4.7,sy*4.7,z),(4.7,sy*4.7,z)],.05,ST,6) for sy in(-1,1)] if z>8 else None; p.tube([(4.7,-4.7,z-6),(4.7,4.7,z)],.035,ST,6)
p.box((0,0,.16),(8.2,9.4,.30),'grate',.02,1); [p.box((sx*4.16,0,.17),(.16,9.6,.40),YE,.03,2) for sx in(-1,1)]; [p.box((x,0,.05),(.2,9.4,.16),DK,.02) for x in(-2.6,0,2.6)]
for sy in(-1,1): # ramps
    p.poly([(-4.0,sy*4.7,.31),(4.0,sy*4.7,.31),(4.2,sy*6.6,-.05),(-4.2,sy*6.6,-.05)],'grate') if False else p.grid(lambda u,v,sy=sy:((u-.5)*8.3,sy*(4.68+2.1*v),.31-.42*v),6,4,'grate',flip=sy<0)
    for s in(-1,1): p.box((s*3.6,sy*4.9,1.3),(.10,.10,2.4),YE,.02); p.cyl((s*3.6,sy*4.9,2.6),.09,.20,'EMIT_ffb040_3',12,bev=.02)
with p.at(-6.6,2.2,0): # charging post
    p.box((0,0,1.2),(.8,.6,2.4),HU,.06,3); p.box((.41,0,1.7),(.02,.42,.5),BK,.01); p.box((.425,0,1.76),(.01,.32,.26),'EMIT_7ad0a0_1.5'); p.tube([(.3,.2,.6),(.9,.4,.3),(1.6,.2,.12),(2.5,-.1,.4)],.07,RB,10,smoothn=6); word(p,'BADGER',(0,-.31,2.1),.7,.14)
with p.at(-6.6,-1.6,0): [p.lathe([(0,.0),(.36,.0),(.38,.05),(.36,.10),(.36,.55),(.385,.58),(.36,.61),(.36,1.02),(.38,1.05),(.33,1.1),(0,1.1)],c,22,c=(x,y,0)) for x,y,c in((0,0,'paint#a8261c@s2'),(.1,-.86,YE),(-.75,-.4,'paint#4e6a74@s2'))]
with p.at(6.7,1.0,0): # bench, tools, the board with one line for every trip
    p.box((0,0,1.0),(1.0,3.4,.10),'planks',.02,2); [p.box((x,y,.5),(.09,.09,1.0),ST,.01) for x in(-.4,.4) for y in(-1.6,1.6)]; p.box((.1,-.9,1.22),(.42,.60,.34),'paint#a8261c',.03,2); p.tube([(.1,-1.15,1.40),(.1,-1.12,1.52),(.1,-.68,1.52),(.1,-.65,1.40)],.02,DK,8,smoothn=3); p.lathe([(0,0),(.05,0),(.05,.12),(.045,.12),(.045,.02),(0,.02)],EN,14,c=(-.2,.5,1.05)); [p.tube([(-.25+R(-.1,.1),.9+i*.13,1.07),(.2+R(-.1,.1),.92+i*.13,1.07)],.014+.006*(i%2),ST,6) for i in range(5)]
    p.box((.55,.2,2.2),(.06,2.0,1.3),'slate@s1',.02,2); [p.box((.515,-.62+.13*(i%5)+(i//5)*.62-(0),2.55-(i//10)*.42),(.012,.028,.28),'PLAIN_e8e4d4_.9_0',0,1,rot=(R(-.08,.08),0,0)) for i in range(23) if i%5!=4 and i<30]
for s in(-1,1): p.tube([(s*5.6,-5.4,0),(s*5.6,-5.4,5.4)],.07,ST,10); [p.lathe([(.10,.28),(.26,.16),(.32,-.10),(.28,-.10),(0,.14)],DK,18,c=(s*5.6+dx,-5.6,5.5),rot=(1.0,0,s*.4)) for dx in(-.4,.4)]; [p.lathe([(0,-.02),(.27,-.07)],'EMIT_ffe6bc_9',18,c=(s*5.6+dx,-5.6,5.5),rot=(1.0,0,s*.4),cap=False) for dx in(-.4,.4)]
c=P('N_cable'); c.tube([(0,0,3.6),(0,0,74)],.05,ST,8); c.tube([(-1.6,-2.2,2.0),(0,0,3.6),(1.6,-2.2,2.0)],.035,ST,6); c.tube([(-1.6,2.2,2.0),(0,0,3.6),(1.6,2.2,2.0)],.035,ST,6)
# ================================================================ the Long Corridor
L('hooks'); p=P('BOARD') # against a wall: back at y=0, facing -y. Hooks at x = -10,-5,0,5,10
p.box((0,-.35,0),(26,.7,2.6),WDK,.22,3); p.box((0,-.72,0),(25,.10,1.7),WDK,.08,2)
for i in range(5):
    x=-10+i*5
    with p.at(x,-.75,0): p.lathe([(0,0),(.55,.02),(.60,.12),(.42,.26),(.2,.3)],BS,22,'y',rot=(0,0,pi)); p.tube([(0,-.2,.1),(0,-.9,.0),(0,-1.5,-.75),(0,-1.4,-1.35),(0,-.95,-1.6)],.19,BS,12,smoothn=5); p.lathe([(0,-.32),(.28,-.2),(.34,0),(.28,.2),(0,.32)],BS,16,c=(0,-.92,-1.62)); p.tube([(0,-.2,.2),(0,-1.1,.7),(0,-1.9,1.5)],.17,BS,12,smoothn=5); p.lathe([(0,-.32),(.28,-.2),(.34,0),(.28,.2),(0,.32)],BS,16,c=(0,-1.95,1.58))
# a child's coat, nineteen metres of it, on a hook. Origin at the hook; the wall is at y=0
L('coat'); c=P('A_coat')
def coat(u,v,o=0.): # u once round, v from collar to hem
    a=u*2*pi; z=-1.0-17.2*v; sh=float(np.interp(v,[0,.05,.10,.2,.5,1],[1.0,1.9,3.9,3.9,3.7,5.6])); dp=float(np.interp(v,[0,.05,.12,.3,1],[.7,1.1,1.5,1.55,2.1])); f=.42*v**1.2*math.sin(a*9+1.2*math.sin(z*.22))+.20*v*math.sin(a*17+z*.3)+.16*nz(math.cos(a)*2,math.sin(a)*2,z*.5,1.,2.); ex=2.4; cx=math.copysign(abs(math.cos(a))**(2/ex),math.cos(a)); sy=math.copysign(abs(math.sin(a))**(2/ex),math.sin(a)); r=1+0; x=(sh+f-o)*cx; y=-2.6+(dp+f*.7-o)*sy; return(x,min(y,-.35),z)
c.grid(lambda u,v:coat(u,v),120,60,FE,closed_u=True); c.grid(lambda u,v:coat(u,.35+.65*v,.10),120,20,'felt#2a2420',closed_u=True,flip=True)
for s in(-1,1): # sleeves
    def slv(u,v,s=s,o=0.): a=u*2*pi; z=-3.0-10.6*v; r=float(np.interp(v,[0,.1,.6,1],[1.75,1.55,1.25,1.35]))-o; w=.10*math.sin(v*34+math.sin(a)*2)*(1 if .35<v<.62 else .35); return(s*(4.1+1.5*v**.7+.2*math.sin(v*3))+(r+w)*math.cos(a),-2.7-.5*math.sin(v*2.2)+(r*.8+w)*math.sin(a),z+.35*math.cos(a)*s*-1)
    c.grid(slv,40,44,FE,closed_u=True); c.grid(lambda u,v:slv(u,.7+.3*v,o=.09),40,6,'felt#2a2420',closed_u=True,flip=True); c.grid(lambda u,v:(lambda q,k:(q[0]+(q[0]-s*(4.1+1.5))*.10*k,q[1]+(q[1]+3.1)*.10*k,q[2]))(slv(u,.86+.14*v),1),40,4,'felt#3a4650',closed_u=True)
    c.lathe([(0,0),(.36,.02),(.38,.10),(.30,.16),(0,.13)],'PLAIN_2a1a12_.3_0',18,'y',c=(s*(5.6)-s*1.3,-3.4,-12.4),rot=(0,0,pi))
for k in range(5): # five button-holes, four buttons. Look on the floor
    z=-4.2-k*2.6; y=coat(.75,(-z-1)/17.2)[1]-.05
    c.box((.75,y,z),(1.3,.06,.16),'PLAIN_1a1512_.9_0',.03)
    if k!=2:
        with c.at(.35,y-.10,z,rx=.08*(k-1.5)): c.lathe([(0,.0),(.62,.0),(.70,.07),(.70,.15),(.56,.17),(.5,.11),(0,.10)],'PLAIN_3a2216_.25_0',30,'y',rot=(0,0,pi)); [c.cyl((sx*.15,-.13,sz*.15),.055,.06,BK,8,'y') for sx in(-1,1) for sz in(-1,1)]
    else: c.tube([(.35,y,z),(.42,y-.18,z-.3),(.30,y-.14,z-.7),(.45,y-.2,z-1.0)],.03,'PLAIN_c8bca0_.9_0',5,smoothn=4)
col_=lambda u,v,o=0.:(lambda a,t:((1.15+1.25*t+o)*math.cos(a),min(-2.6+(.80+.95*t+o)*math.sin(a),-.3),-.75+.35*math.sin(pi*min(1,t*2.4))*(1-t)-1.9*t*t-.9*t*max(0,-math.sin(a))**6))(u*2*pi,v)
c.grid(lambda u,v:col_(u,v),60,10,'felt#6a3a2a',closed_u=True,flip=True); c.grid(lambda u,v:col_(u,v,-.07),60,10,'felt#4a2a20',closed_u=True)
c.tube([(-.7,-1.6,-1.1),(-.3,-1.5,-.1),(.3,-1.5,-.1),(.7,-1.6,-1.1)],.12,'canvas#6a4a30',8,smoothn=5)
c.box((-2.7,coat(.68,.60)[1]-.30,-11.6),(2.6,.5,2.6),FE,.2,3); c.box((-2.7,coat(.68,.60)[1]-.55,-10.4),(2.8,.35,.7),'felt#3a4650',.1,2)
c.grid(lambda u,v:(-3.0+1.1*(u-.5)+.2*math.sin(v*3),coat(.68,.60)[1]-.62-.15*math.sin(v*4+u*3),-10.6+1.5*v),8,8,'canvas#c8bca0'); c.grid(lambda u,v:(-3.0+1.1*(u-.5)+.2*math.sin(v*3),coat(.68,.60)[1]-.60-.15*math.sin(v*4+u*3),-10.6+1.5*v),8,8,'canvas#c8bca0',flip=True) # the corner of a handkerchief
face4(c,[(-.7,-1.75,-1.9),(.7,-1.75,-1.9),(.7,-1.72,-1.35),(-.7,-1.72,-1.35)],'PLAIN_ddd3b4_.9_0')
# four people in agate: cut-paper heads in black, in heavy frames. Back at y=0, facing -y; origin in the middle
SIL=[smoothp([(-1.6,-3.9),(-1.5,-2.4),(-.9,-1.5),(-.55,.2),(-.6,1.9),(-1.1,2.7),(-1.0,3.5),(-.2,3.9),(.7,3.7),(1.1,3.0),(1.9,2.75),(1.95,2.45),(1.0,2.3),(.55,1.9),(.42,.2),(.75,-1.4),(1.7,-2.3),(2.3,-3.9)]), # the long-necked aunt
 smoothp([(-2.6,-3.9),(-2.5,-2.5),(-1.4,-1.7),(-1.5,-.6),(-2.2,.6),(-2.1,2.2),(-1.0,3.3),(.6,3.4),(1.7,2.6),(1.8,1.6),(2.2,.8),(1.75,.5),(1.9,.0),(1.55,-.2),(1.6,-.8),(.9,-1.2),(.7,-1.9),(2.0,-2.6),(2.5,-3.9)]), # somebody almost ordinary
 smoothp([(-2.3,-3.9),(-2.0,-2.6),(-.55,-2.1),(-.45,-.9),(-.5,.7),(-.52,1.2),(-1.5,1.6),(-1.9,2.6),(-1.4,3.5),(-.3,3.9),(.6,3.85),(1.5,3.3),(1.8,2.4),(1.4,1.55),(.45,1.2),(.45,.5),(1.35,.45),(1.35,-.05),(.45,-.1),(.45,-.6),(1.1,-.65),(1.1,-1.1),(.45,-1.15),(.55,-2.1),(2.0,-2.7),(2.4,-3.9)]), # a key, in a collar
 smoothp([(-1.2,-3.9),(-1.1,-3.0),(-.6,-2.6),(-.75,-1.9),(-.95,-1.2),(-.6,-.55),(.1,-.4),(.75,-.7),(.95,-1.3),(1.15,-1.6),(.9,-1.8),(.85,-2.2),(.4,-2.5),(.5,-2.9),(1.1,-3.2),(1.2,-3.9)])] # a small one, at the bottom, with a great deal of empty oval over it
for k in range(4):
    L('portrait%d'%k); p=P('FRAME'); ov=k%2==0; n=40; q=[((3.6 if ov else 3.7)*(math.cos(a) if ov else math.copysign(abs(math.cos(a))**.28,math.cos(a))),4.7*(math.sin(a) if ov else math.copysign(abs(math.sin(a))**.28,math.sin(a)))) for a in np.linspace(0,2*pi,n,endpoint=False)]
    rail(p,q,[(-.35,.05),(-.30,.50),(.05,.62),(.25,.40),(.45,.75),(.85,1.0),(1.15,.75),(1.25,.30),(1.55,.35),(1.65,0)],[WDK,BS2,CI,BS2][k]); rail(p,q,[(-.42,.15),(-.42,.42),(-.28,.46)],BS)
    p.grid(lambda u,v:(q[int(round(u*n))%n][0]*v,-.12,q[int(round(u*n))%n][1]*v),n,4,'agate',uvfn=lambda u,v:(.5+.42*v*math.cos(u*2*pi)+k*.37,.5+.5*v*math.sin(u*2*pi)+k*.21))
    flat(p,[(x*1.0,z*.86) for x,z in SIL[k]],-.17,'PLAIN_0d0b0c_.55_0')
    p.torus((0,-.1,5.9 if ov else 6.0),.45,.10,BS,18,8,'y'); p.box((0,-1.0,-6.6 if ov else -6.7),(2.4,.12,.55),BS,.04,2)
    for a in range(8): t=a*pi/4+.39; p.lathe([(0,.0),(.35,.02),(.30,.22),(0,.32)],BS2 if k else WDK,12,'y',c=(q[int(t/2/pi*n)%n][0]*1.17,-.92,q[int(t/2/pi*n)%n][1]*1.14),rot=(0,0,pi))
L('sconce'); p=P('SCONCE') # a gas bracket: back at y=0, facing -y
p.lathe([(0,0),(1.1,.02),(1.2,.2),(.8,.42),(.35,.5),(.3,.9)],BS,28,'y',rot=(0,0,pi)); p.tube([(0,-.8,0),(0,-1.7,-.7),(0,-2.9,-.8),(0,-3.6,-.2),(0,-3.6,.5)],.17,BS,12,smoothn=5); p.torus((0,-2.2,-.35),.42,.09,BS,20,8,'x'); p.lathe([(.2,.45),(.55,.6),(.62,.8),(.35,.9),(.3,1.2)],BS,20,c=(0,-3.6,0),cap=False); p.box((.42,-3.0,-.78),(.5,.12,.12),BS,.03)
g=P('GLASS_shade'); g.lathe([(.55,.85),(.95,1.3),(1.05,1.9),(.85,2.6),(.75,3.1),(1.0,3.5)],'GLASS_clear',30,c=(0,-3.6,0),cap=False); m=P('N_mantle'); m.lathe([(.18,1.15),(.30,1.4),(.32,1.9),(.22,2.35),(0,2.5)],'EMIT_ffd9a0_5',18,c=(0,-3.6,0))
L('button'); p=P('BUTTON'); p.lathe([(0,.0),(.62,.0),(.70,.07),(.70,.15),(.56,.17),(.5,.11),(0,.10)],'PLAIN_3a2216_.25_0',36)
# ================================================================ a trap in the wall
L('trap'); p=P('TRAP')
beam(p,(0,-2.9,.28),(0,2.9,.28),3.0,.52,WD,2,12); word(p,'LITTLE KING',(0,-2.35,.56),2.2,.42,'z')
[p.cyl((s*1.28,0,.80),.07,.5,ST,8,'x') for s in(-1,1)]
for s in(-1,1): p.tube([(s*(.35+.0275*i),.30*math.cos(i*.75),.80+.30*math.sin(i*.75)) for i in range(38)],.045,ST,6); p.box((s*1.36,0,.70),(.10,.34,.42),DK,.02,2)
p.box((0,-1.5,.58),(.30,.55,.05),BS,.01); b=P('A_bar',(0,0,.80)); b.tube([(-1.24,0,0),(-1.24,2.55,.0),(1.24,2.55,.0),(1.24,0,0),(-1.24,0,0)],.075,ST,10,smoothn=0); t=P('A_plate',(0,-1.05,.66)); t.box((0,.0,.02),(.95,.80,.05),BS2,.01); t.box((0,-.05,.08),(.70,.55,.06),BS2,.01)
r=P('A_rod',(0,2.7,.62)); r.tube([(0,0,0),(0,-3.4,.12)],.035,ST,6)
L('bait'); p=P('BAIT'); flesh(p,lambda x,y,z:smax(smax(rc(x,y,z,(-.5,0,.32),(.5,0,.30),.42,.3),-(np.sqrt((x-.1)**2+(y+.3)**2+(z-.5)**2)-.17),.03),-(np.sqrt((x+.35)**2+(y-.2)**2+(z-.55)**2)-.13),.03)+.02*sn(x,y,z,5,3),(-1.1,-.6,-.2),(1.1,.6,.9),.045,'soap#d8a83a@s1',1600,2.)

# ================================================================ the Coal Hole
L('scuttle'); p=P('SCUTTLE'); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*1.15*math.sin(a)-(1.6*v*v if math.sin(a)<0 else 0),.35+6.6*v+(1.5*v*max(0,-math.sin(a))**2 if v>.5 else 0)))(u*2*pi,2.6+1.5*v**1.3),44,14,'castiron#c8a878@s3',closed_u=True); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*1.15*math.sin(a)-(1.6*v*v if math.sin(a)<0 else 0),.45+6.5*v+(1.5*v*max(0,-math.sin(a))**2 if v>.5 else 0)))(u*2*pi,2.45+1.5*v**1.3),44,14,BK,closed_u=True,flip=True); p.lathe([(0,.0),(2.5,.0),(2.7,.2),(2.6,.5),(0,.5)],CI,36); [p.torus((0,0,z),r,.13,BS,40,8) for z,r in((1.4,2.72),)]; h=P('A_bail',(0,.2,5.6)); h.tube([(-3.7,0,0),(-3.6,-1.6,2.6),(-1.6,-2.6,4.4),(1.6,-2.6,4.4),(3.6,-1.6,2.6),(3.7,0,0)],.16,CI,10,smoothn=5); h.lathe([(.26,-1.2),(.36,-.6),(.36,.6),(.26,1.2)],WDK,16,'x',c=(0,-2.62,4.42))
for i in range(26): a=R(0,6.28); r=R(0,2.6); rock(p,(r*math.cos(a),r*math.sin(a),5.0+R(0,1.5)),(R(.6,1.3),R(.5,1.1),R(.5,1.0)),'castiron#5a5a62',i,10,5,(R(0,3),R(0,3),R(0,3)))
L('shovel'); p=P('SHOVEL'); p.tube([(0,0,3.4),(0,0,14.2)],.34,WD2,14); p.lathe([(.36,3.0),(.46,3.2),(.44,4.6),(.36,4.7)],CI,18,cap=False); p.grid(lambda u,v:((u-.5)*3.9*(1-.12*v),.75*(2*u-1)**2*(1-v*.4)-.35*(1-v),3.4-4.6*v),12,10,CI); p.grid(lambda u,v:((u-.5)*3.9*(1-.12*v),.09+.75*(2*u-1)**2*(1-v*.4)-.35*(1-v),3.4-4.6*v),12,10,CI,flip=True); p.tube([(0,0,14.0),(-.9,0,14.8),(-.9,0,15.6)],.18,WD2,10,smoothn=4); p.tube([(0,0,14.0),(.9,0,14.8),(.9,0,15.6)],.18,WD2,10,smoothn=4); p.cyl((0,0,15.6),.20,2.1,WD2,12,'x',bev=.05)
# ================================================================ the Pantry: preserves, nine metres
def jar(nm,full=.82,tone='6a3a2a',lid=True,crackd=False):
    L(nm); p=P('JAR'); pr=[(0,.06),(2.5,.05),(3.0,.25),(3.1,.7),(3.1,6.0),(2.95,6.8),(2.35,7.45),(2.2,7.7),(2.2,8.2)]
    g=P('GLASS_jar'); g.lathe(pr,'GLASS_clear',44,cap=False,a0=(.5 if crackd else 0),a1=(5.2 if crackd else 2*pi))
    if crackd: [g.poly([(a,b,c) for a,b,c in q],'GLASS_clear') if False else None for q in()]
    if full: p.lathe([(0,.12)]+[(r*.965,z+.05) for r,z in pr[1:4]]+[(3.0,8.2*full*.9),(0,8.2*full*.9+.0)],'PLAIN_%s_.08_0'%tone,40) if False else None
    if lid: p.lathe([(2.05,7.9),(2.45,7.9),(2.48,8.1),(2.48,8.75),(2.35,8.95),(0,9.0)],'enamel#a8352a@s4' if nm!='jar_b' else 'enamel#4a6a7a@s4',44); [p.box((2.49*math.cos(a),2.49*math.sin(a),8.4),(.05,.09,.55),'enamel#a8352a@s4' if nm!='jar_b' else 'enamel#4a6a7a@s4',.02,1,rot=(0,0,a)) for a in np.linspace(0,2*pi,48,endpoint=False)]
    n=P('N_label'); n.grid(lambda u,v:(3.13*math.sin((u-.5)*1.25),-3.13*math.cos((u-.5)*1.25),2.2+2.4*v+.05*math.sin(u*9)),16,6,'PLAIN_ddd0ac_.9_0'); [n.tube([(3.15*math.sin((-.5+.12+j*.055)*1.25),-3.15*math.cos((-.5+.12+j*.055)*1.25),4.15-.42*i+.10*math.sin(j*2.1+i*1.3)*R(.4,1.3)) for j in range(15-(i*5%7))],.020,'PLAIN_2a2438_.7_0',4) for i in range(4)]; [n.tube([(3.15*math.sin(x*1.25),-3.15*math.cos(x*1.25),z) for x in np.linspace(-.46,.46,10)],.018,'PLAIN_a8261c_.6_0',4) for z in(2.32,4.48)]
    return p,P('N_in')
p,q=jar('jar_a') # plums, one hopes
r_=random.Random(5)
for i in range(44):
    a=r_.random()*6.28; r=2.35*math.sqrt(r_.random()); z=.85+(i//8)*1.12+r_.random()*.3
    with q.at(r*math.cos(a),r*math.sin(a),z,r_.random()*3,r_.random()*3,r_.random()*3): q.lathe([(0,-.62),(.38,-.5),(.60,-.18),(.62,.15),(.42,.48),(.12,.58),(0,.52)],'PLAIN_4a1a34_.18_0',14); i%5==0 and q.lathe([(0,.50),(.22,.56),(.30,.44)],'PLAIN_e8dcc0_.15_0',12,cap=False); i%5==0 and q.lathe([(0,.60),(.10,.60),(.13,.54)],'PLAIN_0a0808_.1_0',10,cap=False)
p,q=jar('jar_b') # something in a coil that has not been born
pts=[(1.9*math.cos(t)*(1-.05*t/3),1.9*math.sin(t)*(1-.05*t/3),.8+.42*t) for t in np.linspace(0,12.5,90)]; q._sweep([(V(x),.18+.62*math.sin(pi*min(1,(i+4)/96))**.7) for i,x in enumerate(pts)],'PLAIN_c9a48c_.35_0',14,False,__import__('mathutils').Matrix.Identity(4),True); e=V(pts[-1]); q.lathe([(0,-.9),(.55,-.6),(.75,0),(.55,.7),(.15,1.2),(0,1.3)],'PLAIN_c9a48c_.35_0',18,c=tuple(e+V((-.2,-.3,.2))),rot=(1.2,0,.6)); [q.lathe([(0,-.16),(.16,0),(0,.16)],'PLAIN_1a0c10_.1_0',12,c=tuple(e+V((-.2+s*.5,-.75,.45)))) for s in(-1,1)]; [q.tube([pts[i],(pts[i][0]*1.28,pts[i][1]*1.28,pts[i][2]-.1),(pts[i][0]*1.42,pts[i][1]*1.42,pts[i][2]-.5)],.035,'PLAIN_dab8a4_.4_0',5) for i in range(12,80,5)]
p,q=jar('jar_c') # a lander. Not one of ours, not now
with q.at(0,0,.35,rz=.4):
    q.lathe([(0,2.0),(1.2,2.0),(1.45,2.2),(1.45,2.75),(1.2,2.95),(0,2.95)],'foil#c9a24a',6); q.cyl((0,0,3.3),.35,.7,HU,18); q.lathe([(0,4.2),(.5,4.25),(.95,4.55),(1.1,4.95),(1.05,4.95),(.5,4.35),(0,4.3)],HU,26,cap=False); q.tube([(0,0,3.4),(0,0,5.4)],.05,ST,8)
    for i in range(3): a=i*2.094+.3; c_,s_=math.cos(a),math.sin(a); q.tube([(1.3*c_,1.3*s_,2.4),(1.75*c_,1.75*s_,1.6),(1.95*c_,1.95*s_,.25)],.09,ST,8); q.lathe([(0,.0),(.42,.02),(.40,.14),(.1,.3)],ST,16,c=(1.95*c_,1.95*s_,.12)); q.box((1.0*c_,1.0*s_,3.25),(.45,.45,.45),DK,.04,1,rot=(0,0,a))
    q.tube([(1.2,-.4,2.6),(1.9,-.9,3.0),(2.2,-1.2,1.9)],.05,ST,6); q.box((2.2,-1.2,1.75),(.16,.2,.3),ST,.02)
p,q=jar('jar_d',0,lid=False,crackd=True) # empty, and broken from within
for i in range(16): a=R(5.2,6.9); r=R(3.4,7.5); q.grid(lambda u,v,a=a,r=r,i=i:(r*math.cos(a)+(u-.5)*R(.9,.95)*1.2*(1-v),r*math.sin(a)+(v-.5)*1.3,.10+.08*u+.1*math.sin(i)),2,2,'GLASS_clear')
q.lathe([(2.05,-.4),(2.45,-.4),(2.48,-.2),(2.48,.45),(2.35,.65),(0,.7)],'enamel#a8352a@s4',44,c=(5.6,2.4,1.1),rot=(1.3,.2,.3))
L('cheese'); p=P('CHEESE'); W_2=lambda x,y,z:smax(smax(smax(np.hypot(x,y)-4.6,np.abs(z-1.6)-1.6,.2),-y*math.cos(.55)-np.abs(x)*0+x*math.sin(.55)-0.,.15),-y*math.cos(.55)-x*math.sin(.55),.15)
def che(x,y,z):
    d=smax(smax(smax(np.hypot(x,y)-4.6,np.abs(z-1.6)-1.6,.25),np.abs(x)*math.cos(.5)-y*math.sin(.5),.12),-y,.1)
    for hx,hy,hz,r in((.0,1.6,2.9,.42),(.9,2.9,3.1,.55),(-.8,3.3,3.2,.38),(.1,3.9,3.1,.30),(1.6,3.6,1.5,.62),(-1.4,3.1,1.3,.5),(-.6,1.4,.9,.35),(1.0,2.1,1.9,.45),(-1.7,3.6,2.2,.33)): d=smax(d,-(np.sqrt((x-hx)**2+(y-hy)**2+(z-hz)**2)-r),.05)
    return d+.015*sn(x,y,z,3,3)
flesh(p,che,(-2.9,-.4,-.3),(2.9,5.0,3.6),.09,'soap#e0b048@s2',9000,3.,mfn=lambda c,n:'crust#9a4a2a@s2' if math.hypot(c[0],c[1])>4.45 else 'soap#e0b048@s2')
L('loaf'); p=P('LOAF'); flesh(p,lambda x,y,z:smax(smin(rc(x,y,z,(0,-1.9,1.2),(0,1.9,1.2),1.35,1.35),rc(x,y,z,(0,-1.8,2.0),(0,1.8,2.1),1.55,1.45),.5),-z,.2)+.07*sn(x,y,z,1.4,3)+.10*np.exp(-((np.abs((y*1.1+x*.5)%1.3-.65))/.12)**2)*(z>2.2),(-2.2,-4.0,-.3),(2.2,4.0,4.2),.10,'crust@s2',7000,3.)
# ================================================================ the Glasshouse
def blade(p,a,b,r,k=6,seed=0,m=SE): # one crystal: flat faces, a chisel end
    a,b=V(a),V(b); d=(b-a); ln=d.length; d/=ln; s=d.cross(V((0,0,1)) if abs(d.z)<.9 else V((0,1,0))).normalized(); u=s.cross(d); rg=random.Random(seed); A=sorted([(i+rg.uniform(-.28,.28))/k*2*pi for i in range(k)]); w=[(math.cos(t)*r*(1.0),math.sin(t)*r*.62) for t in A]
    def f(q,v): i=int(q*k)%k; t=q*k-int(q*k); x=w[i][0]*(1-t)+w[(i+1)%k][0]*t; y=w[i][1]*(1-t)+w[(i+1)%k][1]*t; tip=(1 if v<.9 else 1-(v-.9)/.1)*(1 if v>.06 or a.z<0 or a.z>3 else v/.06); cut=(1-tip)*x*.9; return tuple(a+d*(ln*v-(cut if v>=.9 else 0))+s*x*(.35+.65*tip)+u*y*(tip*.94+.06))
    p.grid(f,k*2,12,m,closed_u=True,smooth=False)
L('beam_a'); p=P('BEAM'); blade(p,(0,-19,0),(0,19,0),1.7,6,1); blade(p,(.9,-15,-.7),(1.8,6,-1.0),.9,6,2); blade(p,(-1.0,-6,.6),(-1.7,14,.9),.7,5,3)
L('beam_b'); p=P('BEAM'); blade(p,(0,-13,0),(0,13,0),1.15,6,5); blade(p,(.5,-9,.4),(1.0,9,.8),.55,5,6)
L('druse'); p=P('DRUSE'); [blade(p,(R(-1.6,1.6),R(-1.6,1.6),-.6),(R(-5,5),R(-5,5),R(3,8.5)),R(.28,.75),6,20+i) for i in range(17)]; rock(p,(0,0,-.3),(3.0,2.8,1.1),'haem' if False else 'rock#8a5a40@s4',3)
L('can'); p=P('CAN'); p.lathe([(0,.1),(3.2,.1),(3.45,.3),(3.4,.7),(3.25,1.0),(3.05,6.4),(3.2,6.6),(3.2,6.9),(3.05,6.9)],ENG,48,cap=False); p.lathe([(3.0,6.8),(3.0,3.9),(0,3.8)],'PLAIN_1a2a24_.1_0',40,cap=False); [p.torus((0,0,z),3.22 if z<3 else 3.1,.10,'enamel#e0d8c0@s2',48,8) for z in(1.6,5.8)]; p.grid(lambda u,v:(3.1*math.cos(pi*u),3.1*math.sin(pi*u)*1.0*(1-v)+.1*v,6.8+.7*math.sin(v*1.57)*math.sin(pi*u)+.02),24,8,ENG); sp_=[(0,-3.0,1.6),(0,-5.2,3.0),(0,-7.4,6.0),(0,-8.8,8.6)]; p._sweep([(V(x),r) for x,r in zip(smoothp3(sp_),np.linspace(.95,.42,40))],ENG,16,False,__import__('mathutils').Matrix.Identity(4),False) if 'smoothp3' in globals() else p.tube(sp_,.62,ENG,16,smoothn=6)
with p.at(0,-9.1,9.1,rx=.95): p.lathe([(.5,-.4),(.7,.0),(1.6,1.1),(1.62,1.25)],BS,34,cap=False); p.lathe([(0,1.42),(.9,1.38),(1.62,1.24)],BS,34,cap=False); [p.cyl((.23*math.sqrt(i)*math.cos(i*2.4),.23*math.sqrt(i)*math.sin(i*2.4),1.42-.03*math.sqrt(i)*.23*3),.055,.05,BK,6) for i in range(40)]
p.tube([(0,2.0,7.2),(0,1.4,9.6),(0,3.6,10.6),(0,5.4,8.4),(0,4.6,5.0),(0,3.1,3.2)],.33,ENG,14,smoothn=6); p.tube([(-.0,-2.9,5.6),(0,-7.0,5.6)],.14,ENG,8)
L('pot'); p=P('POT'); p.lathe([(0,.4),(1.6,.4),(1.6,.0),(2.0,.0),(2.75,4.6),(3.15,4.6),(3.2,6.0),(2.95,6.1),(2.75,6.0),(2.6,5.3),(0,5.2)],'crust#c86a44@s3',44); p.grid(lambda u,v:(2.7*v*math.cos(u*6.283),2.7*v*math.sin(u*6.283),5.3+.35*(1-v)+.12*nz(math.cos(u*6.28)*v*3,math.sin(u*6.28)*v*3,0,1.)),24,8,'dirt#8a5a48',closed_u=True); [blade(p,(R(-.5,.5),R(-.5,.5),5.2),(R(-1.7,1.7),R(-1.7,1.7),R(8,14.5)),R(.22,.5),6,60+i) for i in range(6)]; p.box((1.7,-1.4,7.0),(1.0,.10,4.2),'PLAIN_e6e0cc_.6_0',.04,1,rot=(.12,.05,.3)); [p.tube([(1.45+j*.10,-1.62+.02*j,7.9-.45*i+.09*math.sin(j*2+i)*R(.5,1.3)) for j in range(6)],.02,'PLAIN_2a2438_.7_0',4) for i in range(2)]
# ================================================================ the Nursery
L('mobile'); m=P('A_mobile'); m.torus((0,0,0),1.1,.14,WD2,26,8); [m.tube([(1.1*math.cos(a),1.1*math.sin(a),0),(0,0,2.2)],.04,ROPE,5) for a in(0,2.1,4.2)]; m.tube([(0,0,2.2),(0,0,30)],.05,ROPE,5)
for i in range(3): a=i*pi/3; m.tube([(-13*math.cos(a),-13*math.sin(a),-.35),(0,0,.1),(13*math.cos(a),13*math.sin(a),-.35)],.19,WD2,10,smoothn=4)
PL=[(1.05,'a08a78',12.5,5.5,None),(1.7,'d8b87a',12.9,8.5,None),(1.9,'3f7a94',12.7,6.5,'e4e2d8'),(2.35,'b4512c',12.9,11.,None),(3.0,'c9a07a',12.6,7.5,'8a5a3c'),(1.9,'7d8f88',12.8,10.,'c8d2cc')]
for i,(r,c_,d_,dr,ba) in enumerate(PL):
    a=i*pi/3; o=(d_*math.cos(a),d_*math.sin(a),-.35); q=P('A_planet%d'%i,o); q.tube([(0,0,0),(0,0,-dr+r)],.04,ROPE,5); pt='paint#%s@s1'%c_
    q.lathe([(r*math.sin(t),-dr-r*math.cos(t)) for t in np.linspace(0,pi,19)],pt,30,cap=False)
    if ba: [q.lathe([(r*1.004*math.sin(t),-dr-r*1.004*math.cos(t)) for t in np.linspace(t0,t1,4)],'paint#%s@s1'%ba,30,cap=False) for t0,t1 in(((.0,.45),(2.6,3.1415)) if i==2 else((.9,1.1),(1.35,1.75),(2.1,2.25)))]
    if i==3: q.box((0,-r+.02,-dr+.2),(.55,.10,.95),WDK,.04,1); q.cyl((.17,-r-.05,-dr+.15),.05,.06,BS,8,'y') # the red one has a door in it
    if i==5: q.tube([(-r*.9,-.75,-dr-.2),(-.6,-r*1.0,-dr+.5),(.5,-r*1.0,-dr+.45),(r*.9,-.75,-dr-.3)],.10,'paint#e8ece6',8,smoothn=5) # and the grey one a wave
    q.lathe([(0,.2),(.16,.1),(.16,-.1),(0,-.2)],BS,10,c=(0,0,-dr+r+.1))
L('nightlight'); p=P('MOON') # a moon asleep, plugged into the wall. Back at y=0
def mo(x,y,z): # crescent with a face in profile
    d=smax(np.sqrt(x*x+(z)**2+((y+1.3)*2.6)**2)-3.9,-(np.sqrt((x-2.3)**2+z**2*.92+((y+1.3)*.9)**2)-3.35),.9); X=x+1.05; f=smin(d,ell(x,y+1.3,z,(-.05+.0,0,.35),(.95,.55,.42)),.45); f=smin(f,ell(x,y+1.3,z,(-.35,0,-.65),(.60,.5,.26)),.2); f=smin(f,ell(x,y+1.3,z,(-.45,0,-1.15),(.55,.46,.22)),.18); f=smin(f,ell(x,y+1.3,z,(.05,0,-2.1),(.55,.42,.42)),.4); f=smax(f,-ell(x,y+1.3,z,(-.35,-.0,1.25),(.60,1.2,.30)),.3); return smin(f,ell(x,y+1.3,z,(-.75,-.42,1.12),(.62,.36,.40)),.12)
flesh(p,mo,(-4.4,-3.2,-4.4),(2.6,.6,4.4),.075,'PLAIN_f2ddb0_.5_0',22000,3.); p.tube([(-1.25,-2.16,1.02),(-.8,-2.24,.86),(-.35,-2.12,.98)],.05,'PLAIN_5a3a28_.8_0',6,smoothn=4); [p.tube([(x,-2.18,.92),(x-.05,-2.36,.62)],.03,'PLAIN_5a3a28_.8_0',5) for x in(-1.1,-.9,-.7,-.5)]; p.box((-1.6,-.3,0),(2.2,.6,2.2),'PLAIN_d8d2c0_.4_0',.12,2); p.box((-1.6,-.05,0),(3.4,.10,3.4),'PLAIN_c8c2b0_.4_0',.05,2); g=P('N_glow'); g.lathe([(0,0),(.5,0)],'EMIT_ffcf80_.6',12,'y',c=(-1.6,-.62,1.6),cap=False)
for i,(ch,c1,c2) in enumerate((('B','a8352a','e4dcc4'),('A','3f6a8a','e4dcc4'),('D','c8922a','e4dcc4'),('G','4a6a42','e4dcc4'),('E','a8352a','e4dcc4'),('R','6a4a7a','e4dcc4'))):
    L('block_'+ch); p=P('BLOCK'); p.box((0,0,1.15),(2.3,2.3,2.3),'wood#c8a478@s1',.10,2)
    for k in range(4):
        with p.at(0,0,1.15,rz=k*pi/2): rail(p,[(-.92,-.92),(.92,-.92),(.92,.92),(-.92,.92)],[(-.02,1.15),(-.02,1.19),(.12,1.19),(.12,1.15)],'paint#%s@s1'%c1); face4(p,[(-1.55,-1.165,-.98),(1.55,-1.165,-.98),(1.55,-1.165,.98),(-1.55,-1.165,.98)] if False else [(-2.5,-1.165,-.62),(2.5,-1.165,-.62),(2.5,-1.165,.62),(-2.5,-1.165,.62)],'DECAL_'+ch) if False else p.grid(lambda u,v:((u-.5)*1.72,-1.168,(v-.5)*1.72),1,1,'DECAL_'+ch,uvfn=lambda u,v:(.5+(u-.5)*.17,v))
L('cot'); p=P('COT'); beam(p,(-20,0,19),(20,0,19),1.3,1.5,'paint#e0dac6@s3',1,16); beam(p,(-20,0,.7),(20,0,.7),1.3,1.4,'paint#e0dac6@s3',2,16)
for i in range(10):
    x=-19.4+i*4.311; t=1 if i not in(0,9) else 1.5; (i!=6) and p.lathe([(.42*t,1.2),(.42*t,2.2),(.60*t,2.6),(.34*t,3.2),(.30*t,5.5),(.44*t,9.6),(.30*t,13.6),(.34*t,16.6),(.60*t,17.2),(.42*t,17.6),(.42*t,18.6)],'paint#e0dac6@s2',18,c=(x,0,0),cap=False)
[p.lathe([(0,22.4),(.7,22.1),(.95,21.4),(.7,20.7),(.5,20.3),(.7,19.8)],BS,20,c=(s*19.4,0,0),cap=False) for s in(-1,1)]
p.grid(lambda u,v:(-14+9*u,(.95+.25*math.sin(u*19)+.12*math.sin(u*41+v*5))*(1 if v>.35 else -1+v*2/.35) if True else 0,19.95+.0*u-(max(0,v-.42)*15.5*(1+.10*math.sin(u*5)) if v>.42 else(max(0,.30-v)*9))),40,26,'quilt#b8604a@s1'); p.grid(lambda u,v:(-14+9*u,(.80+.25*math.sin(u*19)+.12*math.sin(u*41+v*5))*(1 if v>.35 else -1+v*2/.35),19.85-(max(0,v-.42)*15.5*(1+.10*math.sin(u*5)) if v>.42 else(max(0,.30-v)*9))),40,26,'quilt#8a7a62@s1',flip=True)

# ================================================================ the Ballroom
L('chair'); p=P('CHAIR') # gilt, with a rush seat. 21 m to the top rail
GL='brass#e0c890@s3'
for sx in(-1,1):
    p.lathe([(.34,0),(.46,.4),(.36,1.0),(.56,6.4),(.44,7.4),(.62,8.6),(.62,10.4)],GL,16,c=(sx*4.2,-4.0,0)); p.tube([(sx*3.9,4.4,0),(sx*3.8,4.0,5),(sx*3.8,3.9,10.2),(sx*3.7,4.6,15),(sx*3.5,5.6,20.6)],.48,GL,12,smoothn=5); p.lathe([(0,1.2),(.42,.9),(.6,.3),(.42,-.2),(0,-.3)],GL,16,c=(sx*3.47,5.75,20.9)); p.tube([(sx*4.1,-4,4.6),(sx*3.85,4.1,4.6)],.24,GL,10); p.tube([(sx*4.15,-4,3.2),(sx*3.87,4.1,3.2)],.24,GL,10)
p.tube([(-4.1,-4,5.4),(4.1,-4,5.4)],.26,GL,10); p.tube([(-3.8,4.05,5.4),(3.8,4.05,5.4)],.24,GL,10)
p.grid(lambda u,v:((u-.5)*(9.4-1.2*v),-4.7+9.2*v,10.2-.55*math.sin(pi*u)*math.sin(pi*v)),26,24,'wicker@s4'); p.grid(lambda u,v:((u-.5)*(9.4-1.2*v),-4.7+9.2*v,9.5-.45*math.sin(pi*u)*math.sin(pi*v)),12,12,'wicker@s1',flip=True); p.tube([(-4.7,-4.7,9.85),(4.7,-4.7,9.85),(4.1,4.5,9.85),(-4.1,4.5,9.85)],.42,GL,10,closed=True)
for z,b in((13.2,.2),(16.2,.35),(19.2,.5)): p.grid(lambda u,v,z=z,b=b:((u-.5)*7.3,4.2+(z-12)*.17-b*1.6*math.sin(pi*u),z+(v-.5)*1.3+.25*math.sin(pi*u)),16,2,GL); p.grid(lambda u,v,z=z,b=b:((u-.5)*7.3,4.42+(z-12)*.17-b*1.6*math.sin(pi*u),z+(v-.5)*1.3+.25*math.sin(pi*u)),16,2,GL,flip=True)
L('gramophone'); p=P('CASE'); p.box((0,0,2.2),(8.4,8.4,3.2),WDK,.18,2); p.box((0,0,.45),(9.2,9.2,.9),WDK,.20,2); p.box((0,0,3.95),(9.0,9.0,.45),WDK,.14,2); [p.box((sx*3.0,-4.22,2.2),(.3,.14,2.2),WD2,.05) for sx in(-1,1)]; p.box((0,-4.24,2.2),(3.2,.10,1.5),BS,.05,2); p.box((0,-4.30,2.2),(2.6,.04,1.0),BK,.01)
dd=P('A_disc',(0,-.6,4.45)); dd.lathe([(0,.10),(.45,.10),(.47,.16),(1.3,.16),(1.32,.13),(3.35,.12),(3.4,.05),(3.3,.0),(0,0)],'PLAIN_100f12_.18_0',60); dd.lathe([(.14,.17),(1.28,.175)],'paint#8a2a22',40,cap=False); dd.cyl((0,0,.2),.10,.4,ST,10); [dd.torus((0,0,.125),r,.012,'PLAIN_2a282c_.1_0',60,4) for r in np.linspace(1.5,3.3,16)]; dd.box((.75,0,.19),(.8,.16,.01),'PLAIN_e8d8a8_.8_0')
p.lathe([(3.55,4.2),(3.55,4.42),(0,4.42)],'felt#3a5a3a',44); a=P('A_arm',(3.4,3.2,5.4)); a.tube([(0,0,0),(-.3,-1.2,.5),(-1.4,-3.0,.35),(-1.9,-3.7,-.2)],.24,BS,12,smoothn=5); a.lathe([(0,-.2),(.75,-.16),(.8,.05),(.6,.22),(0,.25)],BS,24,'x',c=(-1.95,-3.8,-.35)); a.tube([(-1.95,-3.8,-1.0),(-1.95,-3.8,-.76)],.05,ST,6)
p.tube([(3.4,3.2,4.1),(3.4,3.2,5.8),(3.2,3.9,7.2),(2.0,4.3,8.6),(.4,3.6,9.8)],.42,BS,14,smoothn=6)
HN=[(.42,0),(.55,1.2),(.85,2.6),(1.4,4.0),(2.3,5.4),(3.7,6.6),(5.4,7.4),(6.1,7.6)]
with p.at(.4,3.6,9.8,rx=1.05):
    p.grid(lambda u,v:(lambda r,h,a:((r*(1+.05*v*v*abs(math.sin(a*4))))*math.cos(a),(r*(1+.05*v*v*abs(math.sin(a*4))))*math.sin(a),h))(float(np.interp(v*7,range(8),[r for r,_ in HN])),float(np.interp(v*7,range(8),[h for _,h in HN])),u*2*pi),64,28,'brass#d8b070@s1',closed_u=True); p.grid(lambda u,v:(lambda r,h,a:((r*(1+.05*v*v*abs(math.sin(a*4)))-.05)*math.cos(a),(r*(1+.05*v*v*abs(math.sin(a*4)))-.05)*math.sin(a),h+.03))(float(np.interp(v*7,range(8),[r for r,_ in HN])),float(np.interp(v*7,range(8),[h for _,h in HN])),u*2*pi),64,28,'paint#7a2a22@s1',closed_u=True,flip=True)
ck=P('A_crank',(4.2,-.6,2.6)); ck.cyl((.4,0,0),.18,.8,ST,12,'x'); ck.tube([(.8,0,0),(.8,0,-1.8)],.16,ST,10); ck.cyl((1.4,0,-1.8),.28,1.2,WD2,14,'x',bev=.05)
# ================================================================ the Chapel
L('organ'); p=P('PIPES') # against the end wall: back at y=0, facing -y. 78 m across, 66 high
random.seed(3); N_=17
for i in range(N_):
    k=abs(i-(N_-1)/2); x=(i-(N_-1)/2)*4.3; h=max(14,62-6.2*k+7*math.cos(k*1.35)); r=1.75-.075*k; y=-3.4+.07*k*k*.6; p.lathe([(.25*r,2.0+k*.35),(.95*r,9),(r,9.6),(r,h),(r*.93,h),(r*.93,h-2.5)],CI if i%3 else 'castiron#b08a6a@s2',22,c=(x,y,0),cap=False); p.box((x,y-r*.93,10.4),(r*1.0,.16,1.5),BK,.02); p.poly([(x-r*.62,y-r*.97,9.6),(x+r*.62,y-r*.97,9.6),(x+r*.40,y-r*1.22,12.4),(x-r*.40,y-r*1.22,12.4)],CI) if False else p.tube([(x-r*.55,y-r*.9,9.7),(x,y-r*1.12,9.5),(x+r*.55,y-r*.9,9.7)],.12,CI,6,smoothn=3)
    for b in(.42,.74): p.torus((x,y,9+(h-9)*b),r*1.03,.12,CI,22,6)
beam(p,(-38,-3.2,2.2),(38,-3.2,2.2),4.4,4.2,WDK,4,20); [beam(p,(-36,-3.4+.0,z),(36,-3.4,z),1.0,1.0,CI,5,14) for z in(22,)]
p.box((0,-7.6,5.2),(17,5.6,1.2),WDK,.2,2); p.box((0,-6.2,2.4),(15,4,4.8),WDK,.2,2)
for i in range(30): x=-7.4+i*.51; p.box((x,-9.6,5.95),(.47,2.6,.36),IVORY,.05,1); (i%7 in(0,1,3,4,5)) and p.box((x+.25,-8.9,6.25),(.28,1.7,.34),'PLAIN_14110f_.25_0',.04,1)
[p.cyl((s*(8.7+.0),-7.2-(i%3)*.9,6.6+(i//3)*1.0),.30,.5,IVORY,14,'x',bev=.05) for s in(-1,1) for i in range(9)]
L('pew'); p=P('PEW') # 34 m of it, worn in one place
beam(p,(-17,.3,9.6),(17,.3,9.6),.9,1.0,WD,3,18); p.box((0,.15,7.0),(33.6,.5,4.6),WD,.05,1); p.grid(lambda u,v:((u-.5)*33.6,-.1-4.0*v,4.9-.10*math.sin(v*2)-.28*math.exp(-((u-.31)/.035)**2)),70,6,WD2); p.grid(lambda u,v:((u-.5)*33.6,-.1-4.0*v,4.35),20,3,WD2,flip=True); p.box((0,-4.1,4.6),(33.6,.3,.62),WD2,.08,2); [flesh(p,lambda x,y,z,X=X:smax(smax(np.abs(x-X)-.45,smin(rc(x,y,z,(X,.2,0),(X,.2,10.4),1.0,.75),smin(rc(x,y,z,(X,-3.8,0),(X,-3.6,6.6),.8,.6),smax(np.abs(y+1.9)-2.3,np.abs(z-3.0)-3.0,.3),.5),.5),.15),-z,.1),(X-1,-5.2,-.3),(X+1,1.6,11.8),.22,WDK,900,5.) for X in(-17,0,17)]
L('hymns'); p=P('BOARD'); p.box((0,-.3,0),(6.4,.6,9.4),WDK,.10,2); rail(p,[(-3.0,-4.5),(3.0,-4.5),(3.0,4.5),(-3.0,4.5)],[(0,.55),(0,.95),(.4,1.0),(.5,.5)],WD2); [p.box((0,-.75,z-1.15),(5.8,.4,.16),WD2,.03) for z in(3.4,1.0,-1.4,-3.4)]; [p.grid(lambda u,v,t=t,z=z:((u-.5)*4.6,-.64,z+(v-.5)*1.9),1,1,'PLAIN_ddd3b8_.8_0') or p.grid(lambda u,v,t=t,z=z:((u-.5)*4.6,-.66,z+(v-.5)*1.7),1,1,'DECAL_'+t,uvfn=lambda u,v:(.5+(u-.5)*.55,v)) for t,z in(('118',3.3),('23',.9),('1 1 8',-1.5))]
# ================================================================ the Bathroom
L('basinwall'); p=P('WALL') # tiled, 46 by 30, with an opening for the mirror 24 by 15. Face at y=0, facing -y; origin on the floor
def tl(x0,x1,z0,z1): p.grid(lambda u,v:(x0+(x1-x0)*u,.0+.10*nz(x0+(x1-x0)*u,z0+(z1-z0)*v,0,.12),z0+(z1-z0)*v),max(2,int((x1-x0)/3)),max(2,int((z1-z0)/3)),TI,uvfn=lambda u,v:((x0+(x1-x0)*u)/14,(z0+(z1-z0)*v)/14)); 
tl(-23,-12,-2,30); tl(12,23,-2,30); tl(-12,12,-2,1.2); tl(-12,12,17,30)
rail(p,[(-12,1.4),(12,1.4),(12,17),(-12,17)],[(-.1,-1.2),(-.1,.5),(.4,.9),(1.0,.7),(1.4,.2),(1.4,-.4)],BS); p.box((0,-1.0,.35),(27,2.6,.5),'slip@s2',.16,2); [p.tube([(s*10.5,-.3,-1.4),(s*10.5,-1.8,-.9),(s*10.5,-1.9,.1)],.24,BS,10,smoothn=4) for s in(-1,1)]
[p.box((x,.6,14.0),(.5,2.0,33),TI,.05) for x in(-23.2,23.2)]; p.box((0,.7,30.2),(46.6,2.2,.6),'slip#6a8a86@s2',.12,2)
for i in range(9): x=R(-22,-13) if i%2 else R(13,22); z=R(3,28); p.box((x,-.12,z),(3.4,.1,3.4),'crust#8a7a68@s1',.02) if i<3 else None
gl_=P('GLASS_mirror'); gl_.grid(lambda u,v:((u-.5)*24.2,.10,1.2+15.9*v),2,2,'GLASS_clear')
L('soap'); p=P('SOAP'); flesh(p,lambda x,y,z:smax(np.sqrt((x/1.55)**2*1.+(np.abs(y)/.98)**2+((z-.55)/.52)**2)*.62-.62,-(np.sqrt(x**2*.25+y**2+(z-1.9)**2)-1.0),.10)+.012*sn(x,y,z,4,3),(-1.7,-1.1,-.1),(1.7,1.1,1.3),.05,'soap@s1',3200,2.4); p.lathe([(0,.0),(1.0,.0),(1.9,.35),(2.0,.55),(1.85,.55),(.9,.16),(0,.14)],'slip#c8d4cc@s2',40,c=(0,0,-.12),rot=None); p.tube([(.2,-.3,1.05),(.9,-.5,.95),(1.3,-.2,.7),(1.7,-.4,.2),(2.3,-.3,.05)],.012,'PLAIN_2a1a10_.4_0',4,smoothn=6) # one hair
L('brush'); p=P('BRUSH'); p._sweep([(V((.05*math.sin(t*3),-2.2+4.4*t,.30+.10*math.sin(t*3.1))),.22 if t<.55 else .22-.10*math.sin((t-.55)/.45*pi)+.05*(t-.55)) for t in np.linspace(0,1,30)],'PLAIN_c4453a_.12_0',14,False,__import__('mathutils').Matrix.Identity(4),True); [p.tube([(x+R(-.02,.02),y+R(-.02,.02),.36),(x*1.35+R(-.06,.06),y+R(-.10,.10),1.05+R(-.06,.03))],.022,'PLAIN_e0d8c0_.6_0',4) for x in(-.13,-.045,.045,.13) for y in np.linspace(1.25,2.12,13) for _ in(0,1)]
L('tap'); p=P('TAP'); p.lathe([(0,0),(1.5,.0),(1.6,.3),(1.0,.6),(.8,1.6)],BS,30,'y',rot=(0,0,pi)); p.tube([(0,-1.2,0),(0,-3.4,.5),(0,-5.6,.3),(0,-6.6,-.9),(0,-6.6,-1.8)],.62,BS,18,smoothn=6); p.lathe([(.60,-1.7),(.74,-1.8),(.74,-2.2),(.60,-2.25)],BS,20,c=(0,-6.6,0),cap=False); p.cyl((0,-2.2,1.0),.40,1.4,BS,16); p.lathe([(0,2.1),(.35,2.05),(.4,1.7),(.2,1.5)],BS,16,c=(0,-2.2,0)); [p.tube([(0,-2.2,1.85),(1.35*math.cos(a),-2.2+1.35*math.sin(a),1.85)],.17,BS,10) or p.lathe([(0,-.25),(.24,-.1),(.24,.1),(0,.25)],BS,12,c=(1.45*math.cos(a),-2.2+1.45*math.sin(a),1.85)) for a in(.5,.5+pi/2,.5+pi,.5+1.5*pi)]; p.lathe([(0,.0),(.35,.0),(.33,.06),(0,.08)],'PLAIN_2f5488_.2_0',18,c=(0,-2.2,2.1))

# ================================================================ the Boiler Room
def rivets(p,r,z,n,m=CI,s=.22): [p.lathe([(0,.0),(s,.0),(s*.7,s*.55),(0,s*.7)],m,7,'x',c=(r*math.cos(a),r*math.sin(a),z),rot=(0,0,a)) for a in np.linspace(0,2*pi,n,endpoint=False)]
L('boiler'); p=P('BOILER') # 48 m to the collar. Door to -y
R0=12.5; prf=[(0,5),(11.2,5),(12.0,5.4),(12.5,6),(12.5,36),(11.8,39.5),(9.4,42.6),(5.6,44.6),(3.4,45),(3.4,48),(3.9,48.2),(3.9,49),(3.2,49)]; p.lathe(prf,CI,72)
for z in(7,14.5,22,29.5,35.5): p.lathe([(12.45,z-.7),(12.72,z-.65),(12.72,z+.65),(12.45,z+.7)],CI,72,cap=False); [rivets(p,12.72,z+dz,64) for dz in(-.38,.38)]
for a in(.9,2.4,3.9,5.5): p.box((12.6*math.cos(a),12.6*math.sin(a),21),(.36,1.7,29),CI,.06,1,rot=(0,0,a)); [p.lathe([(0,.0),(.22,.0),(.15,.12),(0,.15)],CI,7,'x',c=(12.80*math.cos(a+sg*.045),12.80*math.sin(a+sg*.045),z),rot=(0,0,a)) for sg in(-1,1) for z in np.linspace(8,34,24)]
for i in range(6): a=i*pi/3+.5; p.lathe([(1.6,0),(1.7,.5),(1.0,1.4),(1.25,3.4),(2.2,5.6)],CI,18,c=(9.4*math.cos(a),9.4*math.sin(a),0),cap=False)
rail(p,[(-4.0,8.2),(4.0,8.2),(4.0,15.6),(-4.0,15.6)],[(-.6,11.2),(-.6,13.6),(.0,13.9),(.9,13.6),(1.0,11.2)],CI) # the mouth of the furnace
p.box((0,-11.6,11.9),(8.4,.2,7.6),'EMIT_ff5a14_2.2'); g=P('N_fire'); g.box((0,-12.0,9.0),(7.6,1.2,1.2),'EMIT_ff8a2a_4',.3,2); [g.box((x,-13.0,11.9),(.42,.42,7.4),CI,.06) for x in(-2.7,-.9,.9,2.7)]
d=P('A_firedoor',(-4.6,-13.7,11.9)); d.box((4.6,-.35,0),(9.0,.7,8.6),CI,.25,2); [d.box((4.6,-.75,z),(8.4,.3,.8),CI,.08,1) for z in(-2.6,2.6)]; d.lathe([(0,0),(1.3,.05),(1.35,.3),(.8,.5),(0,.55)],BS,24,'y',c=(4.6,-.7,0),rot=(0,0,pi)); d.tube([(8.3,-.8,-.9),(8.5,-1.7,-.5),(8.5,-1.7,.5),(8.3,-.8,.9)],.24,BS,10,smoothn=4); [d.cyl((0,-.2,z),.42,1.9,CI,14) for z in(-2.6,2.6)]
p.lathe([(3.0,0),(3.05,.6),(2.6,.7),(2.6,1.1)],BS,40,'y',c=(6.2,-11.6,27),rot=(0,0,pi+.46)); p.lathe([(0,.35),(2.85,.35)],'PLAIN_e4dcc4_.5_0',40,'y',c=(6.2,-11.6,27),rot=(0,0,pi+.46),cap=False)
with p.at(6.2,-11.6,27,rz=.46): [p.box((2.35*math.sin(t),-.42,2.35*math.cos(t)),(.09,.04,.42 if i%5 else .70),'PLAIN_1a1614_.7_0' if i<20 else 'PLAIN_a8261c_.7_0',0,1,rot=(0,t,0)) for i,t in enumerate(np.linspace(-2.3,2.3,26))]
n_=P('A_needle',(6.2,-11.6,27),(0,0,.46)); n_.box((0,-.52,.95),(.13,.05,2.3),'PLAIN_a8261c_.6_0',.01); n_.cyl((0,-.52,0),.25,.10,BS,16,'y')
p.tube([(12.3,2,30),(16,2.6,30),(18.5,3,27),(18.5,3,12),(20.5,3.4,9),(26,4.4,8)],1.1,CI,18,smoothn=5); p.tube([(-12.3,3,20),(-17,4,20),(-19,4.4,23),(-19,4.4,40),(-17,4,46)],.85,CP+'' if False else 'verdigris@s2',16,smoothn=5); p.torus((-19,4.4,30),1.3,.35,BS,20,8)
with p.at(-19,3.0,31): p.torus((0,-1.2,0),2.0,.20,'paint#a8261c@s2',34,10,'y'); [p.tube([(0,-1.2,0),(2.0*math.cos(a),-1.2,2.0*math.sin(a))],.13,'paint#a8261c@s2',8) for a in(0,1.257,2.513,3.77,5.03)]; p.cyl((0,-.4,0),.25,1.8,ST,12,'y')
def pipe(nm,L_,r,m): L(nm); p=P('PIPE'); p.tube([(0,-L_/2,0),(0,L_/2,0)],r,m,18); [p.lathe([(r,y-.45),(r*1.5,y-.4),(r*1.5,y+.4),(r,y+.45)],m,22,'y',cap=False) for y in(-L_/2+.5,L_/2-.5)]; [p.cyl((r*1.3*math.cos(a),y,r*1.3*math.sin(a)),.12,1.1,ST,6,'y') for y in(-L_/2+.5,L_/2-.5) for a in np.linspace(0,2*pi,8,endpoint=False)]; p.box((0,0,-r*1.0-.8),(.6,.7,1.9),CI,.05); p.torus((0,0,0),r*1.05,.14,CI,24,8,'y')
pipe('pipe_a',30,1.5,CI); pipe('pipe_b',30,.8,'verdigris@s3')
L('cup'); q=P('A_tcup'); p=P('CUP'); q.lathe([(0,.10),(.42,.08),(.46,.0),(.52,.0),(.52,.12),(.80,.45),(.98,1.0),(1.03,1.55),(.99,1.56),(.93,1.0),(.75,.5),(0,.25)],'slip#e4e8e4@s1',44); q.tube([(.98,0,1.30),(1.45,0,1.35),(1.6,0,.95),(1.3,0,.55),(.86,0,.55)],.085,'slip#e4e8e4',10,smoothn=5); q.lathe([(0,1.28),(.96,1.28)],'PLAIN_5a2a12_.06_0',40,cap=False); p.lathe([(.5,-.02),(1.7,.10),(1.95,.30),(1.98,.36),(1.7,.20),(.55,.05),(0,.05)],'slip#e4e8e4@s1',48); q.torus((0,0,1.48),1.035,.018,'paint#2f5488',50,5); p.torus((0,0,.32),1.93,.018,'paint#2f5488',50,5); p.tube([(-1.75,.4,.42),(-.3,1.1,.62),(.9,1.45,.60)],.05,BS2,8,smoothn=4); p.lathe([(0,-.05),(.25,.0),(.27,.05)],BS2,16,c=(1.05,1.5,.55),cap=False)
# ================================================================ Under the Stairs
def boot(nm,k,m,laces=True,welly=False): # origin under the ankle, toe to -y. Real size times twenty-three times k
    L(nm); p=P('BOOT'); q=k
    if welly: f=lambda x,y,z:smax(smin(smin(rc(x,y,z,(0,.2*q,1.2*q),(0,.35*q,9.6*q),1.25*q,1.55*q),rc(x,y,z,(0,.4*q,.95*q),(0,-3.4*q,.75*q),1.05*q,1.0*q),.9*q),ell(x,y,z,(0,-3.6*q,.9*q),(1.25*q,1.35*q,.95*q)),.5*q),-z,.05)+.05*q*np.sin(z/q*2.2+np.sin(x/q*2)*.8)*((z>1.6*q)&(z<4.2*q))
    else: f=lambda x,y,z:smax(smin(smin(rc(x,y,z,(0,.3*q,1.5*q),(0,.55*q,7.0*q),1.15*q,1.38*q),rc(x,y,z,(0,.5*q,1.15*q),(0,-2.6*q,.95*q),1.12*q,1.05*q),.9*q),ell(x,y,z,(0,-3.1*q,1.0*q),(1.25*q,1.35*q,1.05*q)),.5*q),-z+.35*q,.05)+.06*q*sn(x/q,y/q,z/q,1.6,3)+.07*q*np.sin(z/q*4+x/q)*((z>2.2*q)&(z<3.6*q))
    top=(9.6 if welly else 7.2)*q; g=lambda x,y,z:smax(smax(f(x,y,z),z-top,.05),-smax(f(x,y,z)+.16*q,-(z-2.0*q),.1),.04)
    flesh(p,g,(-2.0*q,-5.2*q,-.2*q),(2.0*q,2.4*q,top+.3*q),.13*q,m,9000,4.)
    sole=lambda t:((1.18-.28*math.exp(-((t-.42)/.13)**2)+.05*math.sin(t*3))*q)
    for z0,z1,c_,ex in((0,.38,'rubber#2a2420@s2' if not welly else 'rubber#3a3a34@s2',.10),(.38,.52,'leather#b08a5a@s1',.16)) if not welly else((0,.42,'rubber#8a7a5a@s2',.08),): p.grid(lambda u,v:(lambda a:(math.cos(a)*(sole(.5-.5*math.sin(a))+ex*q),(-1.35+2.95*math.sin(a)*1.0)*q+(ex*q*math.sin(a)),(z0+(z1-z0)*v)*q))(u*2*pi),60,2,c_,closed_u=True); p.grid(lambda u,v:(lambda a:(math.cos(a)*(sole(.5-.5*math.sin(a))+ex*q)*v,(-1.35+2.95*math.sin(a)*v)*q+(ex*q*math.sin(a)*v),z1*q))(u*2*pi),60,3,c_,closed_u=True)
    if not welly: p.box((0,.75*q,.20*q),(2.0*q,1.9*q,.62*q),'rubber#2a2420@s2',.1*q,2)
    if laces:
        for i in range(6): z=(2.6+.62*i)*q; y=(-.95-.10*(i==0)*4+.05*i)*q; [p.torus((s*.42*q,y-.02*q,z),.11*q,.035*q,BS,12,6,'y') for s in(-1,1)]; p.tube([(-.42*q,y-.06*q,z),(0,y-.16*q,z+.25*q),(.42*q,y-.06*q,z+.55*q)],.055*q,'canvas#c8b890',6); p.tube([(.42*q,y-.06*q,z),(0,y-.13*q,z+.25*q),(-.42*q,y-.06*q,z+.55*q)],.055*q,'canvas#c8b890',6)
        [p.tube([(s*.2*q,-1.0*q,6.2*q),(s*1.0*q,-1.8*q,5.8*q),(s*1.5*q,-1.4*q,4.4*q),(s*1.7*q,-1.7*q,3.0*q)],.055*q,'canvas#c8b890',6,smoothn=6) for s in(-1,1)]
    return p
boot('boot_a',1.25,LE); boot('boot_b',.82,'leather#8a8a92@s3'); boot('boot_c',.62,'rubberold#7a2f28@s2',False,True); boot('boot_d',.40,'leather#c8a070@s2')
L('paper'); p=P('PAPER'); [p.grid(lambda u,v,k=k:((u-.5)*18.5,(v-.5)*25,.10+.10*k+.35*abs(math.sin(u*2.6+k*2))*abs(nz(u*4,v*4,k*3.,1.))+.9*max(0,u-.86+.1*k)**1.0*(1 if k else .3)+.05),30,34,NP) or None for k in range(1)]; p.grid(lambda u,v:((u-.5)*18.5,(v-.5)*25,.02),4,4,NP,flip=True)
L('umbrella'); p=P('UMB'); p.lathe([(0,-.2),(.10,0),(.14,1.6),(.55,3.0),(1.0,8.0),(1.15,13.0),(.85,16.2),(.35,16.8),(.22,17.0),(.22,20.0)],'felt#22252c@s2',30,cap=False); [p.tube([(.10*math.cos(a),.10*math.sin(a),1.4),(1.12*math.cos(a+.5),1.12*math.sin(a+.5),8.0),(1.30*math.cos(a+1.1),1.30*math.sin(a+1.1),13.0),(.95*math.cos(a+1.4),.95*math.sin(a+1.4),16.3)],.11,'felt#22252c@s2',7,smoothn=5) for a in np.linspace(0,2*pi,9)[:-1]]; p.torus((0,0,14.6),1.16,.16,'felt#22252c',24,8); p.tube([(0,0,19.8),(0,0,21.4),(0,-.9,22.7),(0,-2.1,22.4),(0,-2.4,21.2)],.30,WD2,12,smoothn=6); p.torus((0,0,20.2),.32,.12,BS,18,8)
# ================================================================ Grandfather
L('dial'); p=P('DIAL') # 48 m across. Face at y=0, facing -y; origin in the middle
p.lathe([(0,-.4),(23.4,-.4),(23.5,.0)],'enamel#e8dfc8@s1',96,'y',rot=(0,0,pi)); p.lathe([(23.3,.2),(23.6,1.6),(25.2,2.2),(26.2,1.2),(26.6,-.6)],BS,96,'y',rot=(0,0,pi),cap=False)
def ink(p,x0,z0,x1,z1,w,y=.48): dx,dz=x1-x0,z1-z0; l=math.hypot(dx,dz); p.box(((x0+x1)/2,-y,(z0+z1)/2),(w,.10,l),'PLAIN_14110f_.5_0',0,1,rot=(0,math.atan2(dx,dz),0))
NUM=['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']
for i,t in enumerate(NUM):
    if i==7: continue # there is no seven on it
    a=i*pi/6
    with p.at(18.2*math.sin(a),0,18.2*math.cos(a),ry=a):
        w=dict(I=1.3,V=2.7,X=2.7); W_=sum(w[c] for c in t); x=-W_/2
        for c in t:
            c0=x+w[c]/2; x+=w[c]
            if c=='I': ink(p,c0,-2.6,c0,2.6,.62)
            if c=='V': ink(p,c0-1.0,2.6,c0,-2.6,.75); ink(p,c0+1.0,2.6,c0,-2.6,.30)
            if c=='X': ink(p,c0-1.0,2.6,c0+1.0,-2.6,.75); ink(p,c0+1.0,2.6,c0-1.0,-2.6,.30)
            [ink(p,c0-w[c]*.40,z,c0+w[c]*.40,z,.16) for z in(-2.6,2.6)] if c=='I' else None
for i in range(60): a=i*pi/30; r0,r1=(21.6,23.0) if i%5==0 else (22.2,23.0); ink(p,r0*math.sin(a),r0*math.cos(a),r1*math.sin(a),r1*math.cos(a),.42 if i%5==0 else .18)
[p.torus((0,-.46,0),r,.07,'PLAIN_14110f_.5_0',96,5,'y') for r in(23.0,22.2,14.4)]
for sx in(-6.2,6.2): p.lathe([(0,0),(.95,.0),(1.05,.2),(.75,.35),(.5,.1)],BS,24,'y',c=(sx,-.4,-5),rot=(0,0,pi)); p.cyl((sx,-.55,-5),.5,.12,BK,14,'y'); p.box((sx,-.78,-5),(.36,.5,.36),ST,.04) # two holes to wind it by
def hand(nm,ln,w,wide): h=P(nm,(0,-1.0,0)); h.lathe([(0,-.5),(1.3,-.4),(1.5,0),(1.3,.4),(0,.5)],'PLAIN_16181f_.3_.8',28,'y'); [h.poly([(x*w,z*ln) for x,z in pts],'PLAIN_16181f_.3_.8',.28,'y') for pts in([(-.35,-.18),(.35,-.18),(.42,.35),(.25,.55),(-.25,.55),(-.42,.35)],[(-.2,.76),(.2,.76),(0,1.)])]; h.torus((0,0,ln*.655),wide,.30,'PLAIN_16181f_.3_.8',30,8,'y'); return h
hand('A_hour',13,1.6,1.5); h=hand('A_min',20,1.2,2.0); h.stack=[M.Translation((0,-.7,0))]; 
L('pendulum'); m=P('A_pend') # hangs 104 m from its spring
m.box((0,0,-50),(1.4,.45,96),BS,.08,2); [m.box((sx*2.6,.2,-62),(.7,.35,66),'verdigris@s1',.05,1) for sx in(-1,1)]; [m.box((0,.1,z),(6.6,.8,1.4),BS,.10,2) for z in(-30,-94.4)]; m.lathe([(0,-1.6),(5,-1.45),(9,-.9),(11.2,0),(9,.9),(5,1.45),(0,1.6)],'brass@s0',72,'y',c=(0,0,-104)); m.torus((0,-1.15,-104),7.4,.22,BS,72,8,'y'); m.torus((0,-1.5,-104),3.0,.20,BS,48,8,'y'); m.lathe([(0,-117.8),(.7,-117.4),(.9,-116.4),(.6,-115.2)],ST,18); m.box((0,0,-1),(3.4,1.2,2.2),CI,.12,2)
L('weight'); p=P('WEIGHT'); p.lathe([(0,0),(2.6,.0),(3.2,.6),(3.2,17.4),(2.6,18),(.8,18.6),(.5,19.6),(0,19.8)],BS,40); [p.torus((0,0,z),3.22,.16,BS,40,8) for z in(1.6,9,16.4)]
for i in range(26): p.torus((0,0,20.5+i*2.5),.95,.24,CI,18,8,'x' if i%2 else 'y')
L('littledoor'); p=P('HOUSE') # one of ours: two metres, painted, at the foot of the clock. Face at y=0, facing -y; a room behind it
p.box((-.62,-.06,1.06),(.14,.20,2.2),'paint#d8d0b8',.02,2); p.box((.62,-.06,1.06),(.14,.20,2.2),'paint#d8d0b8',.02,2); p.box((0,-.06,2.18),(1.46,.24,.16),'paint#d8d0b8',.02,2); p.box((0,-.30,.05),(1.7,.6,.12),'concrete@s2',.03,2)
d=P('A_ldoor',(-.53,0,0)); d.box((.53,0,1.06),(1.04,.06,2.08),'paint#4a7a6a@s1',.01,1); [d.box((.53+sx*.25,sy*.035,z),(.36,.02,h),'paint#41705f@s1',.01,1) for sx in(-1,1) for sy in(-1,1) for z,h in((.52,.72),(1.52,.86))]; [d.lathe([(0,.0),(.035,.01),(.02,.03),(.04,.06),(0,.085)],BS,14,'y',c=(.96,sy*.03,1.0),rot=(0,0,0 if sy>0 else pi)) for sy in(-1,1)]; d.box((.96,-.035,.88),(.05,.01,.12),BS,.004); d.cyl((.96,-.042,.90),.010,.01,BK,8,'y'); d.box((.96,-.042,.875),(.007,.008,.035),BK)
# the room: four metres by three and a half, papered, with one window that looks at the pendulum
q=P('N_room'); f=lambda a,b,c_,dd_,m,uv=2.: q.grid(lambda u,v:tuple(V(a)*(1-u)*(1-v)+V(b)*u*(1-v)+V(c_)*u*v+V(dd_)*(1-u)*v),6,5,m)
f((-2,.1,0),(2,.1,0),(2,3.6,0),(-2,3.6,0),'planks'); f((-2,3.6,0),(2,3.6,0),(2,3.6,2.6),(-2,3.6,2.6),'wallpaper'); f((-2,.1,0),(-2,3.6,0),(-2,3.6,2.6),(-2,.1,2.6),'wallpaper'); f((2,3.6,0),(2,.1,0),(2,.1,2.6),(2,3.6,2.6),'wallpaper'); f((-2,3.6,2.6),(2,3.6,2.6),(2,.1,2.6),(-2,.1,2.6),'plaster')
q.box((.3,2.5,.74),(1.2,.75,.05),'wood',.01,2); [q.box((.3+sx*.53,2.5+sy*.31,.36),(.06,.06,.72),'wood',.01) for sx in(-1,1) for sy in(-1,1)]; [q.box((.3+dx,1.75,.45),(.42,.42,.04),'wood',.01) or [q.box((.3+dx+sx*.18,1.75+sy*.18,.22),(.035,.035,.44),'wood',.004) for sx in(-1,1) for sy in(-1,1)] or q.box((.3+dx,1.55,.78),(.42,.03,.30),'wood',.008) for dx in(0,)]
q.lathe([(0,0),(.09,0),(.11,.03),(.105,.14),(.07,.17),(0,.17)],EN,22,c=(-1.5,3.2,.92)); q.box((-1.5,3.2,.45),(.7,.6,.9),'darkmetal',.02); q.tube([(-1.62,3.2,1.05),(-1.68,3.2,1.10),(-1.70,3.2,1.13)],.012,EN,6); q.lathe([(0,.0),(.10,.02),(.13,.10),(.12,.16)],'EMIT_ffd090_7',18,c=(.3,2.5,1.72),cap=False); q.tube([(.3,2.5,1.88),(.3,2.5,2.6)],.006,RB,4); q.lathe([(.05,.20),(.20,.02),(.19,.02),(.05,.19)],'enamel#4c6a52',22,c=(.3,2.5,1.70),cap=False); q.box((.35,2.45,.775),(.34,.26,.02),'PLAIN_e6dfc8_.9_0',.002,1,rot=(0,0,.1)); q.tube([(.42,2.38,.80),(.50,2.52,.80)],.005,'PLAIN_2a2a30_.4_0',5); q.lathe([(0,0),(.04,.0),(.045,.09),(.04,.09),(.035,.01),(0,.01)],'enamel#d8d2c0',16,c=(.02,2.62,.765)); q.box((-1.2,1.2,.26),(.85,1.9,.34),'quilt#a8604a',.08,3); q.box((-1.2,.42,.47),(.6,.34,.12),'cloth#e4dcc8',.05,3); q.box((1.96,2.2,1.5),(.03,.5,.7),'agate',.01); [q.box((1.9,3.0-.3*i,1.75),(.10,.05,.05),BS,.01) for i in range(5)]; [q.torus((1.84,3.0-.3*i,1.68),.028,.007,CP if i!=2 else ST,14,6,'x') or q.box((1.84,3.0-.3*i,1.60),(.012,.012,.11),CP if i!=2 else ST) for i in range(5) if i!=3] # five hooks for keys, one of them empty
empty('P_lamp_room',(0,0,0)) if False else None
# ================================================================ the Attic
L('trunk'); p=P('TRUNK'); p.box((0,0,2.3),(9.6,5.4,4.6),'leather#7a6a5a@s4',.2,2); p.grid(lambda u,v:((u-.5)*9.7,-2.75*math.cos(pi*v),4.65+1.7*math.sin(pi*v)),12,14,'leather#7a6a5a@s5',flip=True); [p.poly([(sx*4.85,-2.75*math.cos(t),4.65+1.7*math.sin(t)) for t in np.linspace(0,pi,14)],'leather#7a6a5a@s4') if False else p.lathe([(0,0),(2.75,0)],'leather#7a6a5a@s4',28,'x',c=(sx*4.85,0,4.65),a0=0,a1=pi) if False else flat(p,[(0,0)],0,'leather') if False else None for sx in(-1,1)]
for sx in(-1,1): p.grid(lambda u,v,sx=sx:(sx*4.84,-2.75*math.cos(pi*u)*v,4.65+1.7*math.sin(pi*u)*v),14,2,'leather#7a6a5a@s4',flip=sx>0)
for x in(-3.4,0,3.4): p.tube([(x,-2.80,.1),(x,-2.80,4.6)]+[(x,-2.80*math.cos(t),4.65+1.76*math.sin(t)) for t in np.linspace(.2,pi-.2,9)]+[(x,2.80,4.6),(x,2.80,.1)],.24,WD,6)
[p.box((x,-2.86,4.5),(.95,.24,1.5),BS,.06,2) for x in(-1.8,1.8)]; [p.tube([(sx*4.85,-.9,3.2),(sx*5.4,-.6,2.6),(sx*5.4,.6,2.6),(sx*4.85,.9,3.2)],.16,LE,8,smoothn=4) for sx in(-1,1)]; [p.box((R(-3.6,3.6),-2.72,R(1.0,3.4)),(R(1.0,1.8),.03,R(.8,1.3)),'PLAIN_%s_.8_0'%c,0,1,rot=(0,R(-.3,.3),0)) for c in('b8a070','7a8f94','a8604a')]
L('sheet'); p=P('SHEET') # a dust sheet, over something that is sitting
f=lambda x,y:max(17.5*math.exp(-((x/4.0)**4+((y-2.6)/2.4)**4)),10.4*math.exp(-((x/4.9)**6+((y+.4)/5.2)**6)),12.6*math.exp(-(((abs(x)-3.9)/1.2)**4+((y+.8)/4.6)**6)),22.6*math.exp(-((x/2.5)**4+((y-1.7)/2.7)**4)-.10*(x*x+(y-1.7)**2)/4))
p.grid(lambda u,v:(lambda x,y,h:(x*(1+.0*h),y,h*(1-0)+.16*math.sin(x*2.2+y*.6)*min(1,h*.3)+.25*nz(x,y,0,.5)+.08))((u-.5)*15,(v-.5)*17,f((u-.5)*15,(v-.5)*17)),76,80,'canvas#d8d0bc@s4',tile=5) 
L('dolls'); p=P('DOLLS') # the house, five metres high, front off. Fifteen rooms. Origin on the floor, open side to -y
p.box((0,0,.1),(8.4,3.4,.2),WD2,.04,2); p.box((0,1.62,2.7),(8.0,.10,5.0),'paint#e0d6bc@s3',.01); [p.box((sx*3.98,0,2.7),(.10,3.2,5.0),'paint#8a4a3a@s3',.01) for sx in(-1,1)]; [p.box((sx*2.1,.1,6.0),(4.9,3.9,.12),'shingle@s4',.02,1,rot=(0,sx*.50,0)) for sx in(-1,1)]; p.box((2.4,.6,7.0),(.6,.6,1.8),'paint#8a4a3a@s3',.02); p.grid(lambda u,v:((u-.5)*7.8*(1-v),1.60,5.2+1.95*v),2,2,'paint#e0d6bc@s3')
for k in range(1,5): p.box((0,0,.2+k*1.0),(7.9,3.2,.06),WD2,.01) if k<5 else None
WP=['damask','wallpaper','agate','tileold','felt#6a4a5a','newsprint','damask#a08a6a','paint#a8604a','selen','wallpaper#a0b0c0','castiron','damask#6a7aa0','paint#4a6a5a','leather','paint#d8c8a0']
for r_i in range(5):
    for c_i in range(3): x=-2.65+c_i*2.65; z=.25+r_i*1.0; p.grid(lambda u,v:(x+(u-.5)*2.55,1.56,z+.93*v),2,2,WP[r_i*3+c_i],tile=1.4); p.box((x+R(-.6,.6),.9,z+.17),(R(.25,.5),R(.25,.4),.32),[WD2,'felt#5a4a7a','enamel#4c6a52'][(r_i+c_i)%3],.03,2); p.box((x+R(-.7,.7),.3,z+.10),(.22,.22,.20),WD,.02); p.lathe([(0,0),(.05,.02),(.04,.09)],'EMIT_ffd090_3',10,c=(x,.6,z+.80),cap=False)
[p.box((x,0,2.7),(.05,3.2,5.0),'paint#e0d6bc@s1',.005) for x in(-1.32,1.32)]
me=P('A_me',(-2.65,-.7,.27)); me.box((0,0,.10),(.13,.26,.07),'PLAIN_8d8a80_.5_0',.02,2); me.box((0,.02,.16),(.11,.14,.06),'PLAIN_e6e1d2_.5_0',.015,2); me.box((0,-.10,.13),(.10,.12,.03),'PLAIN_e6e1d2_.5_0',.01,2); [me.box((sx*.022,-.10,.147),(.018,.12,.004),'PLAIN_14110f_.5_0') for sx in(-1,1)]; [me.cyl((sx*.075,y,.05),.045,.035,'PLAIN_1a1a1a_.8_0',14,'x') for sx in(-1,1) for y in(-.09,0,.09)]; [me.box((sx*.035,-.165,.115),(.02,.01,.02),'EMIT_fff0d6_6') for sx in(-1,1)]
# ================================================================ the Dumbwaiter
L('hatch'); p=P('HATCH') # in a wall. Face at y=0, facing -y; origin on the sill. Opening 6.4 by 6.4, the box is 8 deep
for sx in(-1,1): p.box((sx*3.75,-.3,3.6),(1.1,1.0,8.6),WDK,.08,2)
p.box((0,-.3,7.2),(8.7,1.08,1.4),WDK,.08,2); p.box((0,-.55,8.2),(9.4,1.5,.5),WDK,.10,2); p.box((0,-.2,-.35),(8.6,1.6,.7),WDK,.08,2); p.grid(lambda u,v:((u-.5)*6.8,-.95-2.6*v,-.05-1.1*v),6,3,WD2)
q=P('CAB'); q.box((0,4.2,-.1),(6.5,8.2,.2),WD2,.02); q.box((0,8.2,3.2),(6.5,.2,6.6),WD,.02); [q.box((sx*3.2,4.2,3.2),(.2,8.2,6.6),WD,.02) for sx in(-1,1)]; q.box((0,4.2,6.5),(6.5,8.2,.2),WD,.02); [q.box((sx*3.05,4.2,1.7),(.12,7.8,.3),BS,.03) for sx in(-1,1)]; q.lathe([(0,.0),(.35,-.05),(.5,-.3)],'EMIT_ffd9a0_4',20,c=(0,4.2,6.35),cap=False); q.lathe([(.12,.1),(.75,-.25),(.72,-.25),(.12,.05)],BS,22,c=(0,4.2,6.38),cap=False)
s_=P('A_shutter',(0,-.15,0)); s_.box((0,0,3.25),(6.4,.16,6.5),'paint#4c5a4a@s2',.02); [s_.box((0,-.12,z),(5.6,.10,2.5),'paint#435041@s2',.04,2) for z in(1.75,4.75)]; s_.box((0,-.28,.5),(1.8,.24,.30),BS,.05,2)
p.lathe([(0,0),(.62,.0),(.70,.12),(.45,.25),(.32,.25)],BS,26,'y',c=(5.2,-.35,2.6),rot=(0,0,pi)); p.lathe([(0,.0),(.28,.0),(.28,.18),(0,.24)],IVORY,18,'y',c=(5.2,-.55,2.6),rot=(0,0,pi)); p.box((5.2,-.4,4.9),(1.7,.14,3.2),BS,.05,2); [p.lathe([(0,0),(.12,0),(.12,.10),(0,.12)],IVORY,12,'y',c=(4.75,-.48,6.1-.38*i),rot=(0,0,pi)) or p.box((5.45,-.48,6.1-.38*i),(.85,.02,.10),BK) for i in range(7)]; ar=P('A_arrow',(0,-.98,7.25)); ar.box((0,-.05,0),(1.3,.10,.16),BS2,.02); ar.poly([(.6,-.28),(1.1,0),(.6,.28)],BS2,.1,'y')

finish('marsland',5)
