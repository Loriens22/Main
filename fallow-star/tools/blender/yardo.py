"""HIGH YARD, outside: landing deck, hulls of the rooms, cradle of half hoops round the ship, arms, cranes, tanks, wings. Axes of yardi.py.  python yardo.py [ao] [shot vX]"""
from solform import *
from craftlib import rcs,dockring
from carve import carve
reset(); K=1.; LO=False; rn=random.Random(5); M0=-1.6; O=[]; MV=[]
HL,HD,HG='hull#ddd6c6','hull#a8a496','hull#8a8f92'; TW='ceram#d3d6d2'; YL='paint#c9922a'; DK='darkmetal'; BK='PLAIN_0a0c0f_.28_0'; HOLE='PLAIN_050607_.85_0'; OR='PLAIN_c25a24_.42_0'; WARM='EMIT_ffd9a0_2'; FLOOD='EMIT_fff1dc_9'; CY='EMIT_86ecff_3'; LG='ceram#c3cad2'
def P_(n,**k): p=Part(n,**k); O.append(p); return p
def FS(c,ax,rz=0.):
    """flat piece of skin: c its middle, ax the way it faces; s to the right as seen from outside, t up (or towards the bow on tops)"""
    R={'x+':Euler((pi/2,0,pi/2)),'x-':Euler((pi/2,0,-pi/2)),'y+':Euler((pi/2,0,pi)),'y-':Euler((pi/2,0,0)),'z+':Euler((0,0,0)),'z-':Euler((pi,0,0))}[ax].to_matrix().to_4x4(); return flatS(M.Translation(c)@R@Euler((0,0,rz)).to_matrix().to_4x4())
def lid(p,S,w,l,m=HL): patch(p,S,rrect(w,l,min(w,l)*.18,3),m,.045,.05,1); [line(p,S,[(s*w*.32,-l*.12),(s*w*.32,l*.12)],.018,'steel',.07) for s in(-1,1)]
def grille(p,S,w,l,n):
    patch(p,S,rrect(w,l,.05,1),HOLE,.008,.01,1)
    for i in range(n): t=(i+.5)/n*l-l/2; p.grid(lambda u,v:S((u-.5)*w*.96,t+(v-.5)*l/n*.5,.012+.035*(1-v)),max(1,round(w/.4)),1,DK)
    rim(p,S,rrect(w+.06,l+.06,.05,1),.03,LG,.015)
def win(p,S,w,l,lit=True): patch(p,S,rrect(w+.24,l+.24,.12,3),LG,.05,.05,1); patch(p,S,rrect(w,l,.09,3),WARM if lit else BK,.065,.015,1)
def rail(p,S,a,b,h=.17): p.tube([S(*a,0),S(*a,h),S(*b,h),S(*b,0)],.020,YL,6,smoothn=0)
def face(p,c,ax,w,h,seed,n=None,wins=0,base=True,m=HL,thick=.10):
    """a side of a module: plates of different size laid over the pressure hull, then whatever the crews have bolted on"""
    r=random.Random(seed); S=FS(c,ax); base and patch(p,S,rrect(w,h,.12,2),m,.0,.14,1); a=max(1,round(w/2.9)); b=max(1,round(h/1.75)); put=[]
    for i in range(a):
        for j in range(b):
            q=r.random(); 
            if q<.80: patch(p,(lambda s,t,h_,i=i,j=j:S(-w/2+(i+.5)*w/a+s,-h/2+(j+.5)*h/b+t,h_)),rrect(w/a-.07,h/b-.07,.06,1),r.choice([m,m,m,HD,TW]),.03+.012*(q<.3),.04,1)
    for _ in range((n if n is not None else int(w*h*.16))*4):
        if len(put)>=(n if n is not None else int(w*h*.16)): break
        x,y=r.uniform(-w/2+.7,w/2-.7),r.uniform(-h/2+.6,h/2-.6)
        if any(abs(x-a_)<1.5 and abs(y-b_)<1.2 for a_,b_ in put): continue
        put.append((x,y)); Q=lambda s,t,h_:S(x+s,y+t,h_+.035); k=r.random()
        if len(put)<=wins: win(p,Q,.62,.40,r.random()<.8)
        elif k<.26: lid(p,Q,r.uniform(.6,1.2),r.uniform(.5,.9),r.choice([HL,TW,HD]))
        elif k<.42: grille(p,Q,r.uniform(.6,1.1),r.uniform(.4,.7),6)
        elif k<.62: L=r.uniform(.8,1.8); rail(p,Q,(-L/2,0),(L/2,0))
        elif k<.76: e=[(-.4,-.3),(-.4,.3),(.5,.3),(.5,.1)]; line(p,Q,e,.035,r.choice(['steel','PLAIN_c5763a_.4_0','rubber']),.05); [p.box(Q(a_,b_,.03),(.12,.12,.12),DK,.02,1) for a_,b_ in(e[0],e[-1])]
        elif k<.9: p.box(Q(0,0,.12),(.46,.46,.46) if ax[0]=='z' else (.46,.46,.46),r.choice([HG,TW,'foil#c9a25a']),.05,1); p.box(Q(.0,.0,.36),(.2,.2,.2),DK,.02,1)
        else: p.lathe([(.16,0),(.16,.05),(.05,.07),(.03,.5),(0,.52)],DK,8,c=Q(0,0,0),rot=tuple((V(S(0,0,1))-V(S(0,0,0))).to_track_quat('Z','Y').to_euler()))
def beam(p,a,b,w,m=TW,d=None): A,B=V(a),V(b); q=(B-A); c=(A+B)/2; p.box(tuple(c),(w,q.length,d or w),m,.05,1,rot=tuple(q.to_track_quat('Y','Z').to_euler()))
def lamp_(p,c,to,r=.42):
    d=(V(to)-V(c)).normalized(); e=tuple(d.to_track_quat('Z','Y').to_euler()); p.lathe([(r*.5,-.35),(r*.9,-.12),(r*1.05,.0),(r*1.05,.06),(r*.96,.06)],DK,18,c=tuple(c),rot=e); p.lathe([(0,.035),(r*.94,.03)],FLOOD,18,c=tuple(c),rot=e)
def beacon(p,c,col='ff3a2a',r=.12): p.cyl((c[0],c[1],c[2]-.10),r*1.6,.08,DK,12); p.lathe([(r,0),(r*.95,r),(r*.5,r*1.7),(0,r*1.8)],f'EMIT_{col}_9',12,c=(c[0],c[1],c[2]-.06))
def fence(p,P,h=1.08,m=YL,col=True):
    for a,b in zip(P,P[1:]):
        A,B=V(a),V(b); L=(B-A).length; n=max(1,round(L/2.0)); [p.tube([A.lerp(B,i/n),A.lerp(B,i/n)+V((0,0,h))],.028,m,7,smoothn=0) for i in range(n+1)]; [p.tube([A+V((0,0,q)),B+V((0,0,q))],.024,m,7,smoothn=0) for q in(h,h*.55)]
        if col: d=B-A; p.colbox(tuple((A+B)/2+V((0,0,.6))),(L,.12,1.2),rot=(0,0,atan2(d.y,d.x)))
# ================================================================ landing deck
D=P_('YDECK'); DX0,DX1,DY0,DY1=-76.,-30.6,80.35,130.; cx,cy=-53.3,104.
for i in range(8):
    for j in range(9): x0,x1=DX0+(DX1-DX0)*i/8,DX0+(DX1-DX0)*(i+1)/8; y0,y1=DY0+(DY1-DY0)*j/9,DY0+(DY1-DY0)*(j+1)/9; D.box(((x0+x1)/2,(y0+y1)/2,M0-.15),(x1-x0-.03,y1-y0-.03,.30),('etch#8d959c' if rn.random()<.6 else 'etch#7c848b' if rn.random()<.7 else 'etch#9aa1a6') if hypot((x0+x1)/2-cx,(y0+y1)/2-cy)>8 else 'satin#8a9298',.012,1)
D.box((cx,(DY0+DY1)/2,M0-.55),(DX1-DX0-.6,DY1-DY0-.6,.5),DK,.05,1); D.colbox(((DX0+DX1)/2,(DY0+DY1)/2,M0-.4),(DX1-DX0,DY1-DY0,.8)); D.colbox((-53.3,80.1,M0-.2),(2.4,1.2,.4)); D.box((-53.3,80.16,M0-.06),(2.2,.5,.12),'steel',.01,1)
Z_=M0+.006
def paint(P,m,z=Z_): D.grid(lambda u,v:(P[0]+(P[2]-P[0])*u,P[1]+(P[3]-P[1])*v,z),1,1,m,smooth=False)
for r0,r1,m in((9.2,9.75,'PLAIN_e4dcc8_.6_0'),(6.1,6.35,'PLAIN_d6a52c_.6_0')): D.lathe([(r0,0),(r1,0)],m,72,c=(cx,cy,Z_),cap=False)
for a in range(4): 
    with D.at(cx,cy,0,rz=a*pi/2): D.grid(lambda u,v:(-.16+.32*u,10.2+3.2*v,Z_),1,1,'PLAIN_e4dcc8_.6_0',smooth=False)
for s in(-1,1): paint((cx+s*1.35-.06,81.,cx+s*1.35+.06,96.),'PLAIN_d6a52c_.6_0'); [D.box((cx+s*1.62,81.5+i*1.45,M0+.03),(.16,.34,.06),DK,.015,1) for i in range(11)]; [D.box((cx+s*1.62,81.5+i*1.45,M0+.064),(.09,.22,.010),CY,0) for i in range(11)]
for i in range(8): paint((cx-1.1,82.2+i*.62,cx+1.1,82.5+i*.62),'PLAIN_e4dcc8_.6_0',Z_+.001) if i<3 else None
D.box((cx,117.2,Z_),(6.4,1.25,.002),'DECAL_HIGH YARD  1',0,uvr=(1,1,0,0),face='+z')
for i in range(44): # lights along the edge
    t=i/44*4; k=int(t); u=t-k; c=((DX0+.5+(DX1-DX0-1)*u,DY1-.4),(DX1-.4,DY1-.5-(DY1-DY0-1)*u),(DX1-.5-(DX1-DX0-1)*u,DY0+.4),(DX0+.4,DY0+.5+(DY1-DY0-1)*u))[k]
    if k==2 and abs(c[0]+53.3)<2.4: continue
    D.box((*c,M0+.06),(.26,.26,.12),DK,.03,1); D.box((*c,M0+.125),(.16,.16,.012),'EMIT_ffb060_6' if i%4==0 else CY,0)
fence(D,[(-56.2,DY0+.15,M0),(DX0+.15,DY0+.15,M0),(DX0+.15,DY1-.15,M0),(DX1-.15,DY1-.15,M0),(DX1-.15,DY0+.15,M0),(-50.4,DY0+.15,M0)])
for i in range(3): # clamps under the shuttle's feet
    x,y=((cx,cy-5.2),(cx-1.75,cy+4.7),(cx+1.75,cy+4.7))[i]; D.lathe([(1.05,0),(1.05,.05),(.92,.07),(.92,.02),(0,.02)],YL,32,c=(x,y,M0)); q=Part(f'A_yclamp{i}',origin=(x,y,M0)); MV.append(q)
    for a in(0,pi/2,pi,3*pi/2):
        with q.at(0,0,0,rz=a+pi/4): q.box((.66,0,.12),(.34,.26,.24),DK,.03,2); q.box((.56,0,.28),(.42,.20,.10),OR,.02,1); q.box((.40,0,.24),(.10,.22,.14),'rubber',.02,1); q.cyl((.74,0,.27),.05,.30,'steel',12,'y')
for i in range(9): # eyes to lash cargo to
    for j in range(10): x,y=DX0+3+(DX1-DX0-6)*i/8,DY0+3+(DY1-DY0-6)*j/9; (hypot(x-cx,y-cy)>10.5 and abs(x-cx)>2.4) and (D.lathe([(.13,0),(.13,.012),(.09,.014),(.09,.004),(0,.004)],DK,14,c=(x,y,M0)),D.tube([(x-.08,y,M0+.012),(x+.08,y,M0+.012)],.012,'steel',6))
for x0,x1 in((DX0+.7,-56.4),(-50.2,DX1-.7)): [D.grid(lambda u,v,x=x:(x+.55*v+.42*u,DY0+.55+.55*v,Z_),1,1,'PLAIN_d6a52c_.6_0' if k%2==0 else 'PLAIN_16181b_.6_0',smooth=False) for k,x in enumerate(np.arange(x0,x1-.9,.42))]
for a in np.linspace(0,2*pi,24,endpoint=False): D.box((cx+7.8*cos(a),cy+7.8*sin(a),M0+.02),(.22,.22,.04),DK,.01,1); D.box((cx+7.8*cos(a),cy+7.8*sin(a),M0+.042),(.13,.13,.008),CY,0)
# shelter on the far side: a hangar without doors
HX0,HX1,HY0,HY1,HZ=-75.6,-66.4,86.,124.,M0+7.4
for y in[HY0+(HY1-HY0)*i/6 for i in range(7)]: beam(D,(HX0,y,M0),(HX0,y,HZ),.42); beam(D,(HX1,y,HZ-.6),(HX0,y,HZ),.36); beam(D,(HX0,y,HZ-2.4),(HX0+3.4,y,HZ-.25),.18,YL); 
beam(D,(HX1,HY0-.3,HZ-.6),(HX1,HY1+.3,HZ-.6),.5,YL); beam(D,(HX0,HY0-.3,HZ),(HX0,HY1+.3,HZ),.42)
for i in range(6):
    y=HY0+(HY1-HY0)*(i+.5)/6; w=(HY1-HY0)/6-.5; face(D,(HX0-.1,y,M0+3.6),'x+',w,6.6,50+i,3,0,True,HD); face(D,(HX0-.35,y,M0+3.6),'x-',w,6.6,60+i,4,0,True,HL)
    D.box(((HX0+HX1)/2,y,HZ-.14),(HX1-HX0,w,.16),HL,.03,1,rot=(0,atan2(.6,HX1-HX0),0)); D.box(((HX0+HX1)/2+.5,y,HZ-.52),(3.4,.5,.12),DK,.03,1); D.box(((HX0+HX1)/2+.5,y,HZ-.59),(3.2,.36,.02),FLOOD,0)
D.colbox((HX0,(HY0+HY1)/2,M0+3.5),(.6,HY1-HY0,7)); r=random.Random(9)
for i,(x,y,w,l,h) in enumerate(((-73.4,89.,2.4,3.4,2.2),(-73.5,92.6,2.2,2.6,1.6),(-73.4,92.6,1.8,2.2,3.0),(-70.6,89.4,1.6,1.6,1.4),(-73.6,121.,2.4,3.2,2.4),(-70.8,121.4,2.0,2.0,1.6),(-73.6,117.2,2.0,2.4,1.8))):
    z=M0 if h<2.9 else M0+1.62; h=h if h<2.9 else 1.3; m=r.choice(['corrugated#c2a24a','corrugated#8fa0a8','corrugated#b8643a','corrugated#5f7a86']); D.box((x,y,z+h/2),(w,l,h),m,.04,1); [D.box((x+a*w/2,y+b*l/2,z+h/2),(.14,.14,h+.04),DK,.02,1) for a in(-1,1) for b in(-1,1)]; D.colbox((x,y,z+h/2),(w,l,h))
with D.at(-71.6,104.6,M0+1.7): # a tug between two jobs
    D.box((0,0,0),(2.6,3.6,1.7),'hull#d8b24a',.30,3); D.lathe([(.95,0),(.95,.25),(.74,.6),(.3,.85),(0,.9)],'GLASS_tug',24,c=(0,-1.75,.1),rot=(pi/2,0,0)); [D.box((s*1.55,.2,.2),(.7,2.2,.9),HL,.16,2) for s in(-1,1)]; [rcs(D,(s*1.95,a,.45),(0,s*pi/2,0),.8) for s in(-1,1) for a in(-.8,1.3)]; [D.tube([(s*.8,-1.6,-.6),(s*1.0,-2.9,-.9),(s*.4,-3.6,-.5)],.09,OR,8) for s in(-1,1)]; [D.tube([(s*1.0,a,-.8),(s*1.3,a,-1.68)],.08,'steel',8) for s in(-1,1) for a in(-1.2,1.3)]; [D.box((s*1.3,a,-1.66),(.5,.5,.08),DK,.02,1) for s in(-1,1) for a in(-1.2,1.3)]; D.colbox((0,0,-.2),(4.2,4.4,3.))
for x,y in((DX0+1.2,DY1-1.2),(DX1-1.2,DY1-1.2),(DX1-1.2,DY0+1.4)): beam(D,(x,y,M0),(x,y,M0+9),.28,YL); [lamp_(D,(x+dx*.6,y+dy*.6,M0+9.1),(cx,cy,M0)) for dx,dy in((0,0),(.0,1.),(1.,0))]; beacon(D,(x,y,M0+9.7)); D.colbox((x,y,M0+2),(.4,.4,4))
for y in(88.,100.,112.,124.): truss(D,(DX0+1,y,M0-2.4),(DX1-1,y,M0-2.4),3.0,16,TW,.11,.06)
truss(D,(-62.,82.,M0-4.4),(-62.,129.,M0-4.4),4.4,11,TW,.16,.09)
# ================================================================ hulls round the rooms
Y=P_('YMOD'); g=.34
def hullbox(x0,x1,y0,y1,z0,z1,seed,sides='x+x-y+y-z+z-',wins=(0,0),nz=None):
    X0,X1,Y0,Y1,Z0,Z1=x0-g,x1+g,y0-g,y1+g,z0-g-.1,z1+g; C=((X0+X1)/2,(Y0+Y1)/2,(Z0+Z1)/2)
    for i,(ax,c,w,h) in enumerate((('x+',(X1,C[1],C[2]),Y1-Y0,Z1-Z0),('x-',(X0,C[1],C[2]),Y1-Y0,Z1-Z0),('y+',(C[0],Y1,C[2]),X1-X0,Z1-Z0),('y-',(C[0],Y0,C[2]),X1-X0,Z1-Z0),('z+',(C[0],C[1],Z1),X1-X0,Y1-Y0),('z-',(C[0],C[1],Z0),X1-X0,Y1-Y0))):
        if ax in sides: face(Y,c,ax,w,h,seed*10+i,None,wins[0] if ax=='x-' else wins[1] if ax=='x+' else 0)
    for a,b,q in((X0,Z0,1),(X1,Z0,1),(X0,Z1,1),(X1,Z1,1)): Y.box((a,C[1],b),(.24,Y1-Y0+.1,.24),LG,.06,2)
    for a in(X0,X1):
        for y in(Y0,Y1): Y.box((a,y,C[2]),(.24,.24,Z1-Z0+.1),LG,.06,2)
    for z in(Z0,Z1):
        for y in(Y0,Y1): Y.box((C[0],y,z),(X1-X0+.1,.24,.24),LG,.06,2)
    n=max(1,round((Y1-Y0)/6.)); 
    for i in range(1,n): y=Y0+(Y1-Y0)*i/n; [Y.box((C[0],y,z),(X1-X0+.16,.30,.16),TW,.04,1) for z in(Z0,Z1)]; Y.box((X0,y,C[2]),(.16,.30,Z1-Z0+.1),TW,.04,1)
def bandside(x,y0,y1,z0,s0,s1,z1,seed,cut=()):
    """starboard side with a long window: a strip under it, a strip over it, frames where the posts are"""
    X=x+g; Z0,Z1=z0-g-.1,z1+g; L=y1-y0+2*g; C=(y0+y1)/2
    for a,b,k in((Z0,s0-.02,1),(s1+.02,Z1,2)):
        Y.box((X-.13,C,(a+b)/2),(.26,L,b-a),HL,.04,1); face(Y,(X,C,(a+b)/2),'x+',L-.3,b-a-.1,seed+k,int(L*.5),0,False)
    [Y.box((X-.10,C,z),(.40,L,.09),LG,.03,1) for z in(s0,s1)]; Y.box((X+.12,C,s1+.20),(.26,L-.4,.05),LG,.02,1); Y.box((X+.12,C,s1+.165),(.20,L-.6,.016),'EMIT_ffe9c8_3',0)
hullbox(-55.,-51.6,74.35,79.55,M0,M0+2.9,11,'x+x-z+z-y+'.replace('y+',''),(1,1)); 
for s in(-1,1): Y.box((-53.3+s*1.55,79.84,M0+1.35),(1.2,.36,3.4),HL,.05,1); Y.box((-53.3+s*.98,80.02,M0+1.12),(.16,.24,2.3),YL,.03,1)
Y.box((-53.3,79.84,M0+2.78),(4.2,.36,.95),HL,.05,1); Y.box((-53.3,80.02,M0+2.30),(2.1,.24,.16),YL,.03,1); Y.box((-53.3,80.06,M0+2.78),(1.9,.06,.42),BK,.02,1); Y.box((-53.3,80.094,M0+2.78),(1.8,.004,.351),'DECAL_AIRLOCK^',0,uvr=(0,0,1,1),face='+y'); [lamp_(Y,(-53.3+s*1.5,80.15,M0+3.0),(-53.3+s*1.2,84,M0),.16) for s in(-1,1)]
hullbox(-55.,-51.6,40.3+g,74.05,M0,M0+2.9,12,'x-z+z-',(9,0)); bandside(-51.6,40.8,74.0,M0,M0+.84,M0+2.38,M0+2.9,120)
hullbox(-56.5,-50.3,-20.,40.,M0,M0+4.1,13,'x-z+z-y-y+'.replace('y-y+',''),(6,0)); bandside(-50.3,-20.,29.6,M0,M0+.80,M0+3.45,M0+4.1,130); bandside(-50.3,32.6,40.,M0,M0+.80,M0+3.45,M0+4.1,134)
for y,ax,x0,x1 in((40.+g,'y+',-51.2,-49.96),(40.+g,'y+',-56.84,-55.4),(-20.-g,'y-',-51.6,-49.96),(-20.-g,'y-',-56.84,-55.)): Y.box(((x0+x1)/2,y,M0+1.9),(x1-x0,.12,4.9),HL,.03,1)
Y.box((-53.4,40.34,M0+3.6),(5.0,.12,1.6),HL,.03,1); Y.box((-53.4,-20.34,M0+3.3),(4.0,.12,2.2),HL,.03,1); Y.box((-53.4,-20.34,M0-.2),(4.0,.12,.5),HL,.03,1)
Y.box((-50.05,31.1,M0+3.45),(.5,3.4,2.0),HL,.04,1); Y.box((-50.05,31.1,M0-.3),(.5,3.4,.5),HL,.04,1)
Y.box((-49.9,9.,M0+5.35),(.16,15.,1.7),HD,.05,1); Y.box((-49.81,9.,M0+5.35),(.004,14.,1.365*2 if 0 else 1.365),'DECAL_HIGH YARD^',0,uvr=(0,0,1,1),face='+x'); [beam(Y,(-49.95,y,M0+4.3),(-49.95,y,M0+6.3),.18) for y in(1.8,9.,16.2)]; [lamp_(Y,(-48.6,y,M0+4.3),(-49.9,y,M0+5.6),.14) for y in(4.,9.,14.)]
hullbox(-70.,-57.2,0.,14.,M0,M0+3.5,14,'x-z+z-y+y-',(5,0)); hullbox(-70.,-57.2,16.,34.,M0,M0+5.2,15,'x-z+z-y+y-',(4,0))
# gangway: the fixed length, with a lattice over it
for s,ax in((1,'y+'),(-1,'y-')):
    yy=31.+s*(1.4+.24)
    for a,b in((M0-.24,M0+.84),(M0+2.10,M0+2.84)): Y.box((-37.1,yy,(a+b)/2),(25.6,.20,b-a),HL,.03,1); face(Y,(-37.1,yy+s*.10,(a+b)/2),ax,25.4,b-a-.06,160+s+int(a*3),9,0,False)
    for i in range(13): Y.box((-49.9+i*2.14,yy,M0+1.3),(.20,.30,3.2),TW,.04,1)
face(Y,(-37.1,31.,M0+2.86),'z+',25.6,3.1,171); face(Y,(-37.1,31.,M0-.26),'z-',25.6,3.1,172); Y.box((-24.1,31.,M0+2.74),(.5,3.6,.34),YL,.04,1); Y.box((-24.1,31.,M0-.20),(.5,3.6,.30),YL,.04,1); [Y.box((-24.1,31.+s*1.66,M0+1.3),(.5,.34,3.1),YL,.04,1) for s in(-1,1)]
truss(Y,(-49.,31.,M0+4.0),(-24.,31.,M0+4.0),2.0,12,TW,.08,.045); [lamp_(Y,(-25.,31.+s*1.4,M0+3.0),(-8.,31.,-1),.24) for s in(-1,1)]
G=Part('A_ygang',origin=(-24.6,31.,M0)); MV.append(G) # hull of the length that runs out
for s in(-1,1):
    for a,b in((-.14,.84),(2.10,2.52)): G.box((7.3,s*(1.22+.16),(a+b)/2),(14.4,.10,b-a),TW,.02,1)
    [G.box((.2+i*2.05,s*1.40,1.2),(.16,.12,2.7),LG,.02,1) for i in range(8)]
G.box((7.3,0,2.52),(14.4,2.9,.10),TW,.02,1); G.box((7.3,0,-.16),(14.4,2.9,.10),TW,.02,1); [G.tube([(14.62,1.45*sx if 0 else 0,0)],.1,'rubber',6) for sx in()]; 
for a,b in(((14.55,-1.42,-.2),(14.55,1.42,-.2)),((14.55,1.42,-.2),(14.55,1.42,2.6)),((14.55,1.42,2.6),(14.55,-1.42,2.6)),((14.55,-1.42,2.6),(14.55,-1.42,-.2))): G.tube([a,b],.13,'rubber',10,smoothn=0)
for s in(-1,1): G.box((14.3,s*1.55,1.2),(.5,.22,2.9),YL,.04,1); [lampc for lampc in()]
# tunnel and cupola from outside
XC,ZC=-53.3,M0+1.15
for j in range(17): y=-20.6-(37.4)*j/16; Y.torus((XC,y,ZC),1.86,.10,TW,24,8,'y')
for i in range(8):
    a=pi/8+pi/8+i*pi/4; q=1.80; i in(3,7,1) or [Y.box((XC+q*cos(a),-20.6-37.4*(j+.5)/16,ZC+q*sin(a)),(1.28,2.2,.07),HL if (i+j)%3 else HD,.015,1,rot=(0,-a+pi/2,0)) for j in range(16)]
Y.lathe([(1.7,0),(2.3,-.6),(2.62,-1.0)],HL,40,c=(XC,-58.,ZC),rot=(-pi/2,0,0),cap=False) if 0 else Y.grid(lambda u,v:(XC+(1.85+.62*v)*cos(2*pi*u),-57.8-1.25*v,ZC+(1.85+.62*v)*sin(2*pi*u)),40,2,HL)
# ================================================================ keel, tanks, wings, laboratories
Q=P_('YKEEL'); KX,KZ=-62.,-13.
truss(Q,(KX,-92.,KZ),(KX,80.,KZ),6.0,28,TW,.26,.13); [beam(Q,(KX+s*1.6,y,KZ+3.),(x,y,M0-.6),.36,YL) for y in(-10.,7.,25.,45.,66.) for s,x in((-1,-66. if 0<y<35 else -56.),(1,-52.5))]
for y in range(-86,78,12): Q.box((KX+rn.uniform(-1.4,1.4),y,KZ+rn.uniform(-1.2,1.2)),(rn.uniform(1.4,2.6),rn.uniform(2,4.5),rn.uniform(1.2,2.2)),rn.choice([HL,HG,'foil#c9a25a',TW]),.16,2)
for q,m in((-2.2,'steel'),(-1.7,'PLAIN_c5763a_.4_0'),(2.1,'steel'),(1.6,'PLAIN_2f6f8a_.4_0')): Q.tube([(KX+q,-90,KZ+3.3),(KX+q,-20,KZ+3.4),(KX+q,78,KZ+3.3)],.16,m,8)
for i,y in enumerate((-78.,-67.,-46.,-35.)): # tanks: spheres in rings, with what feeds them
    c=(KX-9.5,y,KZ+1.); Q.lathe([(0,-4.6),(2.3,-4.0),(4.0,-2.3),(4.6,0),(4.0,2.3),(2.3,4.0),(0,4.6)],'foil#d8c9a0' if i%2 else 'ceram#e2e2dc',40,c=c); Q.torus(c,4.72,.18,DK,48,8,'z'); [Q.torus((c[0],c[1],c[2]+s*3.2),3.45,.10,TW,40,6,'z') for s in(-1,1)]; [beam(Q,(c[0]+4.4*cos(a),c[1]+4.4*sin(a),c[2]),(KX-2.6,y+4*sin(a)*.6,KZ+(2 if a>0 else -2)),.22,TW) for a in(.5,-.5)]; Q.tube([(c[0],c[1],c[2]+4.6),(c[0],c[1],c[2]+5.5),(c[0]+4,c[1],c[2]+5.6),(KX-2.2,c[1],KZ+3.3)],.15,'steel',8,smoothn=6)
for i in range(3): # laboratories: cylinders lying across, lit portholes, joined to the corridor
    y=47.5+i*9.; c=(-65.5,y,.2); Q.lathe([(0,-7.4),(1.6,-7.1),(3.0,-6.3),(3.2,-5.4),(3.2,5.4),(3.0,6.3),(1.9,6.9),(1.5,8.6)],[HL,TW,HL][i],36,c=c,rot=(0,pi/2,0)); [Q.torus((c[0]+a,y,.2),3.24,.10,LG,36,6,'x') for a in(-5.4,-1.8,1.8,5.4)]
    for k in range(6): a=.35+k*.30; S=cyls(0,0,3.2); 
    for sx in(-3.6,0,3.6):
        for a in(.25,1.1,2.05,2.9): n=V((0,cos(a),sin(a))); q=V(c)+V((sx,0,0))+n*3.2; e=tuple(n.to_track_quat('Z','Y').to_euler()); Q.lathe([(.46,0),(.46,.07),(.34,.09)],LG,18,c=tuple(q),rot=e); Q.lathe([(0,.05),(.34,.05)],WARM if rn.random()<.75 else BK,18,c=tuple(q),rot=e)
    [beam(Q,(c[0]+s*4,y,-3.),(KX+s*2.6,y,KZ+3),.30,TW) for s in(-1,1)]
for i in range(5): # radiators standing over the keel
    y=-14.-i*0+(-1)**0*0+4.2*i-2.; x=-74.; Q.box((x-1.5,y+8.,9.8),(.14,3.7,17.),'radiator',.02,1); [Q.tube([(x-1.5,y+8.+s*1.9,1.2),(x-1.5,y+8.+s*1.9,18.4)],.10,TW,8) for s in(-1,1)]; beam(Q,(x-1.5,y+8.,1.4),(-70.4,y+8.,1.2),.4,TW)
for y in(74.,-84.): # wings of cells, two and two
    truss(Q,(KX-3,y,KZ),(KX-66,y,KZ),1.7,30,TW,.09,.05)
    for s in(-1,1):
        for k in range(7): x=KX-9.5-k*8.; Q.box((x,y+s*7.4,KZ),(7.6,12.2,.07),'solar',.01,1); [Q.box((x+a*3.85,y+s*7.4,KZ),(.10,12.4,.16),TW,.02,1) for a in(-1,1)]; Q.tube([(x,y+s*.9,KZ),(x,y+s*13.5,KZ)],.07,'steel',6)
    Q.cyl((KX-4.4,y,KZ),1.3,1.6,HG,24,'x',.12)
for c,r,to in(((-66.,78.,9.),3.6,(-90.,90.,40.)),((-58.,-88.,4.),2.8,(-80.,-120.,40.))): # dishes
    d=(V(to)-V(c)).normalized(); e=tuple(d.to_track_quat('Z','Y').to_euler()); Q.lathe([(0,0),(r*.4,.10*r),(r*.75,.30*r),(r,.55*r)],'ceram#e8e8e2',44,c=c,rot=e,cap=False); Q.lathe([(r,.55*r),(r*.75,.28*r),(r*.4,.08*r),(0,-.03)],HG,44,c=c,rot=e,cap=False); [Q.tube([V(c)+d.to_track_quat('Z','Y')@V((r*.9*cos(a),r*.9*sin(a),.5*r)),V(c)+d*r*1.0],.05,'steel',6) for a in(0,2.1,4.2)]; Q.box(tuple(V(c)+d*r*1.0),(.4,.4,.4),DK,.05,1); beam(Q,tuple(V(c)-d*.3),(KX,c[1],KZ+3),.5,TW)
for x,y,z in((KX-68,74,KZ),(KX-68,-84,KZ),(KX,-93,KZ),(-66,-20,7)): beacon(Q,(x,y,z+1.0),'ff3a2a',.24)
for s in(-1,1): rcs(Q,(KX+s*3.2,-90,KZ),(0,s*pi/2,0),2.6); rcs(Q,(KX+s*3.2,76,KZ-3),(0,s*pi/2,0),2.6)
# ================================================================ the cradle: half hoops open to starboard, so that she can slide out sideways
C=P_('YCRA'); R0=42.2
def hoop(y,a0=1.36,a1=2*pi-1.36,n=13,w=2.4):
    P=[(R0*cos(a0+(a1-a0)*i/n),y,R0*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    for a,b in zip(P,P[1:]): truss(C,a,b,w,4,TW,.13,.07,(0,1,0))
    for p_ in P[1:-1]: C.box(p_,(w*.9,w*1.1,w*.9),HG,.2,1,rot=(0,-atan2(p_[2],p_[0]),0))
    for i in(0,-1): beacon(C,(P[i][0],y,P[i][2]+1.6*(1 if i==0 else -1)),'ff3a2a',.2); C.box(P[i],(1.2,3.2,3.0),YL,.2,2,rot=(0,-atan2(P[i][2],P[i][0]),0))
    for i in(2,4,9,11): q=V(P[i])*.955; lamp_(C,tuple(q),(0,y+rn.uniform(-8,8),0),.60); beam(C,P[i],tuple(q),.22,DK)
    beam(C,(-41.4,y,-6.),(KX+3,y,KZ),.7,TW); beam(C,(-39.6,y,-14.5),(KX+3,y,KZ-1.8),.5,TW)
HY=(38.,6.,-18.,-42.,-78.); [hoop(y) for y in HY]
for a in(1.7,2.45,3.83,4.58): [truss(C,(R0*cos(a),y0+1.2,R0*sin(a)),(R0*cos(a),y1-1.2,R0*sin(a)),1.7,int(abs(y1-y0)/2.4),TW,.09,.05) for y0,y1 in((-78.,-42.),(-42.,-18.),(-18.,6.))]
def stage(x,y,z,w,l,ax=1): # hanging platform
    C.box((x,y,z),(w,l,.12),'grate',0); C.box((x,y,z-.10),(w,l,.12),DK,.02,1); [C.tube([(x+a*w/2,y+b*l/2,z),(x+a*w/2,y+b*l/2,z+4.5)],.03,'steel',6,smoothn=0) for a in(-1,1) for b in(-1,1)]; fence(C,[(x-w/2,y-l/2,z),(x+w/2,y-l/2,z),(x+w/2,y+l/2,z),(x-w/2,y+l/2,z),(x-w/2,y-l/2,z)],1.05,YL,False); C.box((x-w/2+.4,y+l/2-.5,z+.4),(.6,.6,.7),rn.choice([OR,HG,HL]),.04,1); C.box((x,y,z-.18),(.3,l*.7,.03),'EMIT_ffe9c8_3',0)
for x,y,z in((-29.,-18.,17.),(-28.,6.,16.),(-27.,-42.,-19.),(-29.,6.,-18.),(-16.,38.,22.),(-22.,-42.,20.)): stage(x,y,z,2.6,6.5); beam(C,(x,y,z+4.5),tuple(V((x,0,z+4.5)).normalized()*40.6+V((0,y,0))),.26,YL)
for i,(y,xe,z,m) in enumerate(((38.,-9.95,.0,'n'),(6.,-23.9,0.,'t'),(-18.,-23.9,0.,'t'),(-42.,-13.2,0.,'n'))): # arms: sleeve on the hoop, boom, head with two pads
    C.box((-41.6,y,z),(3.4,3.0,3.0),YL,.25,2); L=xe+40.; A=Part(f'A_yarm{i}',origin=(-40.,y,z)); MV.append(A); truss(A,(0,0,0),(L-1.6,0,0),1.5,int(L/1.6),'ceram#d8b35a',.09,.05); A.box((L-1.3,0,0),(.8,2.6,2.6),HG,.15,2); [A.box((L-.55,s*1.0,0),(1.0,.5,2.0),YL,.10,2) for s in(-1,1)]; [A.box((L-.06,s*1.0,0),(.14,.7,2.3),'rubber',.05,2) for s in(-1,1)]; [A.tube([(.5,s*.5,.95),(L*.4,s*.5,.92),(L*.4+.6,s*.5,.2),(L-1.4,s*.6,.8)],.09,['PLAIN_c5763a_.4_0','PLAIN_2f6f8a_.4_0'][s>0],7) for s in(-1,1)]; A.box((L-1.3,0,1.45),(.5,.9,.3),DK,.05,1); A.box((L-1.02,0,1.45),(.02,.7,.18),'EMIT_ffb060_6',0)
for i,y in enumerate((50.,-52.)): # two cranes on the keel
    WAY=[(KX+4,y,KZ+2),(-48.4,y,-6.2),(-48.4,y,10.2),(-46.,y,14.)]; [beam(C,a_,b_,1.1,TW) for a_,b_ in zip(WAY,WAY[1:])]; [C.box(q_,(1.7,1.7,1.7),HG,.2,2) for q_ in WAY[1:3]]; C.lathe([(1.7,0),(1.7,.8),(1.3,1.1)],HG,28,c=(-46.,y,14.)); A=Part(f'A_ycrane{i}',origin=(-46.,y,15.1)); MV.append(A); A.box((0,0,.9),(2.6,2.6,1.8),YL,.25,2); A.box((1.0,-.9,1.1),(1.2,.6,1.0),'GLASS_tug',.1,1); truss(A,(1.0,0,1.8),(25.,0,6.2),1.3,17,'ceram#d8b35a',.08,.045); truss(A,(-1.0,0,1.6),(-7.5,0,2.2),1.2,5,'ceram#d8b35a',.08,.045); A.box((-8.,0,2.0),(2.0,2.2,1.6),HG,.15,2); A.tube([(-1,0,2.2),(0,0,5.0),(24.,0,6.8)],.04,'steel',6,smoothn=0); [A.tube([(24.6,s*.12,6.),(24.6,s*.12,-2.)],.02,'steel',5) for s in(-1,1)]; A.box((24.6,0,-2.3),(.5,.4,.7),YL,.08,2); A.torus((24.6,0,-3.0),.24,.06,'steel',18,7,'x',a0=-2.4,a1=1.6); beacon(A,(25.,0,7.2),'ff3a2a',.16)
# ---------------------------------------------------------------- done
for n,l in(('P_ysite',(cx,cy,M0)),('P_ysign',(-49.8,9.,M0+5.3)),*[(f'P_yflood{i}',(R0*.95*cos(a),y,R0*.95*sin(a))) for i,(y,a) in enumerate(((38.,2.0),(6.,4.2),(-18.,2.0),(-42.,4.2),(-78.,2.4)))]): empty(n,l)
OB=[p.build(38) for p in O]+[p.build(38) for p in MV]
for o in OB:
    if o.name in('YMOD','YCRA','YKEEL'): carve(o,[(-70.02,-56.80,0.,14.,M0-.02,M0+3.54),(-70.02,-56.80,16.,34.,M0-.02,M0+5.24),(-54.98,-51.62,40.32,79.73,M0+.02,M0+2.88)]) 
print('EXPORT tris',{o.name:sum(len(f.vertices)-2 for f in o.data.polygons) for o in OB}); build_cols('COL_yo')
if arg('ao'): bake_ao(OB,int(os.environ.get('SPP',8)),3.0)
if arg('shot'):
    V_={'a':((60,150,62),(-34,10,-2),30),'b':((-20,150,14),(-56,96,-2),34),'c':((-53.3,122,3.2),(-40,40,-1),22),'d':((-10,60,20),(-52,20,0),30),'e':((-110,-60,50),(-50,10,0),30),'f':((-44,20,8),(-52,31,0),24),'g':((30,-120,-30),(-40,-20,0),32)}
    for k,(c,l,le) in V_.items():
        if arg('v'+k) or arg('vall'): render(os.environ['SCR']+f'/yo_{k}.jpg',c,l,le,(960,640),int(os.environ.get('RS',8)),sky=(.10,.14,.22),sky_e=.5,sun_e=4.0)
if not arg('noexp'): export('yardo')
