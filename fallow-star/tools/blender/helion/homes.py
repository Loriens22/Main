"""SWALLOW COURT, Residential Arc: two wings of brick and a tower of homes round a garden. 84 by 100 m of ground, middle at sector 201, 90 m towards the ships; +y looks at the station.
Three open galleries tie everything together. On the ground a grocer's, a kitchen for everybody, a clinic, a room for heavy things; above it a flat that is yours, two that are somebody's, a room for children, one for washing, one for making, one for pictures; on top the gardens.
HMT is the house, HM00.. its rooms. homes.py [shot v=abc n=1,2] -> raw/hel_homes.glb, src/helion/homes.json"""
from hp import *
from hr import *
reset(); Z=[.02,5.85,11.65,17.5]; ZT=23.3; HT=97.; YB,YF=-34.,30.; XI,XO=24.,40.; GX,GY=21.4,-17.4; TX,TB,TF=20.,-44.,-20.; YC=-36.
BRK='MEGA_a9694c_.82_0_b'; BRW='MEGA_d9cfc0_.8_0_b'; PLS='PLAIN_ece7dc_.85'; PLW='PLAIN_dfe6e2_.85'; OAK='MEGA_b08c62_.45_0_o'; ASH='MEGA_d6bd95_.5_0_o'; TER='MEGA_cfc9bd_.24_0_z'; TIL='MEGA_e8ebe6_.16_0_t'; TIG='MEGA_7fa095_.18_0_t'; TIO='MEGA_c9884a_.2_0_t'; PAV='MEGA_b7a893_.8_0_p'; STEEL='MEGA_4a5258_.45_.5_w'; BRZ=BRZ_; CRP='PLAIN_56646a_.95'; GRA='MEGA_6a8a42_.95_0_l'; SOIL='MEGA_4a3c2c_.95_0_v'; SANDM='PLAIN_d9c08a_.95'; WHB='PLAIN_f3efe6_.5'; QLT=['PLAIN_7a3f36_.95','PLAIN_d9b36a_.95','PLAIN_3f6a6e_.95','PLAIN_e8e0d0_.95','PLAIN_8a9a5a_.95','PLAIN_c97a5a_.95']
ST=strun(Z[1]-Z[0],1)+.02; LF=[(-2.6,-34.4),(2.6,-34.4)]; SH=[rect(2.6,2.56,(x,y-.02)) for x,y in LF]; WA_=(-17.8,-15.); WB_=(15.,17.8); WY_=(-33.9,-21.2)
ccw=lambda P: P if area(P)>0 else P[::-1]
U_=A((-XO,YB),(-TX,YB),(-TX,TB),(TX,TB),(TX,YB),(XO,YB),(XO,YF),(GX,YF),(GX,GY),(-GX,GY),(-GX,YF),(-XO,YF))
def fac(b,q,p0,p1,z0,z1,G=(),m=BRK,inn=PLS,fr=STEEL,t=.34,glass=True):
    """a wall with openings (from, to, sill, head, panes): the inside is to the left of the way from p0 to p1"""
    p0,p1=A(*p0),A(*p1); L=float(np.linalg.norm(p1-p0)); d=(p1-p0)/L; a=math.atan2(d[1],d[0]); nn=A(-d[1],d[0]); cut=sorted(G); x=0.; S_=[]
    def solid(x0,x1,za,zb,coll=True):
        if x1-x0<.01 or zb-za<.01: return
        c=(x0+x1)/2; b.boxes([(c,-.07-(t-.07)/2,(za+zb)/2)],[(x1-x0,t-.07,zb-za)],m); b.boxes([(c,-.035,(za+zb)/2)],[(x1-x0,.07,zb-za)],inn); coll and b.col((c,-t/2,(za+zb)/2),(x1-x0,t,zb-za))
    with b.at((*p0,0),Rz(a)):
        for g in cut: solid(x,g[0],z0,z1); x=g[1]
        solid(x,L,z0,z1)
        for g in cut:
            x0,x1,s,h=g[:4]; solid(x0,x1,z0,z0+s); solid(x0,x1,z0+h,z1)
            if q<2:
                b.boxes([((x0+x1)/2,-t-.02,z0+h+.12)],[(x1-x0+.3,.09,.24)],CC); s>.05 and b.boxes([((x0+x1)/2,-t/2-.05,z0+s-.02)],[(x1-x0+.12,t+.22,.06)],W2)
    if glass:
        for g in cut:
            if len(g)>4 and g[4]: c=p0+d*g[0]-nn*.2; e=p0+d*g[1]-nn*.2; glasswall(b,q,tuple(c),tuple(e),z0+g[2],z0+g[3],(g[1]-g[0])/g[4],g[5] if len(g)>5 else 1,fr,.07)
def part(b,q,p0,p1,z0,z1,G=(),m=PLS,m2=None,t=.16,fr=WLT):
    """a wall inside, with doorways (from, to, head)"""
    p0,p1=A(*p0),A(*p1); L=float(np.linalg.norm(p1-p0)); d=(p1-p0)/L; a=math.atan2(d[1],d[0]); x=0.; m2=m2 or m
    with b.at((*p0,0),Rz(a)):
        def s_(x0,x1,za,zb):
            if x1-x0>.01 and zb-za>.01: c=(x0+x1)/2; b.boxes([(c,t/4,(za+zb)/2)],[(x1-x0,t/2,zb-za)],m); b.boxes([(c,-t/4,(za+zb)/2)],[(x1-x0,t/2,zb-za)],m2); b.col((c,0,(za+zb)/2),(x1-x0,t,zb-za))
        for g in sorted(G):
            s_(x,g[0],z0,z1); s_(g[0],g[1],z0+g[2],z1); x=g[1]
            if fr and q<2: b.boxes([(g[0]+.03,0,z0+g[2]/2),(g[1]-.03,0,z0+g[2]/2),((g[0]+g[1])/2,0,z0+g[2]-.03)],[(.06,t+.06,g[2]),(.06,t+.06,g[2]),(g[1]-g[0],t+.06,.06)],fr)
        s_(x,L,z0,z1)
def ceil_(b,q,x0,x1,y0,y1,z,m=LIN,beams=0,bm=OAK): # a ceiling, with beams if asked for
    b.poly([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],m,True)
    if beams and q<2: L=y1-y0; b.boxes([((x0+x1)/2,y0+L*(i+.5)/beams,z-.13) for i in range(beams)],[(x1-x0,.16,.26)],bm)
def floor_(b,x0,x1,y0,y1,z,m): b.poly([(x0,y0,z+.012),(x1,y0,z+.012),(x1,y1,z+.012),(x0,y1,z+.012)],m)
def mezz(b,q,x0,x1,y0,y1,z,sx,sy,a,cut,m=ASH): # a half storey to sleep on: deck, rail, its stair
    zt=z+2.72; b.boxes([((x0+x1)/2,(y0+y1)/2,zt-.11)],[(x1-x0,y1-y0,.20)],m); b.boxes([((x0+x1)/2,(y0+y1)/2,zt-.22)],[(x1-x0-.1,y1-y0-.1,.03)],LIN); b.col(((x0+x1)/2,(y0+y1)/2,zt-.11),(x1-x0,y1-y0,.22)); stair(b,q,(sx,sy,z+.012),a,2.70,.95,0,m,m); return zt
def books(b,q,p,a,L=2.,n=5,h=2.1,seed=0): # a wall of books and small things
    with b.at(p,Rz(a)):
        b.boxes([(-.17,0,h/2)],[(.03,L,h)],WLT); b.boxes([(0,s*L/2,h/2) for s in(1,-1)],[(.36,.03,h)],WLT); b.boxes([(0,0,.05+(h-.08)*i/n) for i in range(n+1)],[(.36,L,.028)],WLT); b.col((0,0,h/2),(.38,L+.05,h))
        if q: b.boxes([(-.02,0,.05+(h-.08)*(i+.42)/n) for i in range(n)],[(.22,L-.1,.25)],[CLO[(i+seed)%10] for i in range(n)][0]); return
        r=np.random.default_rng(seed); 
        for i in range(n):
            y=-L/2+.05; z0=.066+(h-.08)*i/n
            while y<L/2-.12:
                if r.random()<.12: k=r.uniform(.12,.3); y+=k; continue
                if r.random()<.07: R_=r.uniform(.05,.09); b.lathe([(R_*.6,0),(R_,.07),(R_*.5,.16),(R_*.62,.2)],CLAY[int(r.integers(5))],12,(-.02,y+R_,z0)); y+=R_*2+.03; continue
                w=r.uniform(.018,.05); hh=r.uniform(.19,.30); d=r.uniform(.15,.22); b.boxes([(-.14+d/2,y+w/2,z0+hh/2)],[(d,w*.94,hh)],CLO[int(r.integers(10))]); y+=w
def lampion(b,q,p,l=1.,m=WHB,r=.24,on=-1): # a paper lamp on its cord; on: the switch it hangs from, its light is then put there by the game
    x,y,z=p; b.rod((x,y,z),(x,y,z+l),.008,DK,4); q<2 and b.lathe([(r*math.cos(u),r*.86*math.sin(u)) for u in np.linspace(-1.35,1.35,(11,5)[q])],'EMIT_ffe0b0_2.2' if on<0 else 'PLAIN_efe2cb_.9',(22,10)[q],(x,y,z-.1),sharp=False)
    if on>=0 and q==0: fx(b,'glow',(x,y,z-.1),0.,float(r),on)
def kitch(b,q,p,a,L=3.6,c=TEA,tile=TIL,seed=0): # a kitchen along a wall: cupboards, sink, hob, kettle, things on hooks
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.44)],[(.60,L,.80)],c,bev=.01); b.boxes([(.01,0,.89)],[(.66,L+.02,.04)],WLT if seed%2 else MRB,bev=.006); b.boxes([(-.30,0,1.22)],[(.02,L,.62)],tile); b.boxes([(-.12,0,1.98)],[(.36,L,.70)],c,bev=.01); b.boxes([(0,0,.03)],[(.52,L,.06)],DK); b.col((0,0,.46),(.62,L,.92)); b.col((-.12,0,1.98),(.36,L,.7))
        if q: return
        n=int(L/.6); b.boxes([(.305,-L/2+(i+.5)*L/n,.46) for i in range(n)],[(.014,L/n-.02,.74)],c,bev=.004); b.boxes([(.325,-L/2+(i+.5)*L/n,.76) for i in range(n)],[(.02,.16,.012)],BRS); b.boxes([(.07,-L/2+(i+.5)*L/n,1.98) for i in range(n)],[(.014,L/n-.02,.64)],c,bev=.004); b.boxes([(-.1,0,1.60)],[(.2,L-.1,.02)],WRM)
        y=-L*.22; b.boxes([(.02,y,.90)],[(.40,.50,.02)],STL,bev=.004); b.boxes([(.02,y,.895)],[(.34,.44,.02)],DK); b.rods([(-.2,y,.91),(-.2,y,1.16),(-.02,y,1.16)],[(-.2,y,1.16),(-.02,y,1.16),(-.02,y,1.10)],.012,STL,8)
        y=L*.20; b.boxes([(.02,y,.914)],[(.48,.56,.008)],BLK); [b.lathe([(.085,.919),(.088,.9195),(.088,.919)],'EMIT_ff6a3a_1.2',18,(.02+sx*.11,y+sy*.13,0)) for sx,sy in((1,1),(-1,-1))]; b.lathe([(.09,0),(.10,.05),(.10,.13),(.095,.135),(.085,.13)],[COP,STL,CER][seed%3],18,(.13,y+.13,.922)); b.boxes([(.27,y+.13,1.03)],[(.14,.02,.014)],DK)
        b.lathe([(.075,0),(.085,.08),(.06,.16),(.02,.18),(.02,.2),(0,.2)],[CER,RSE,COP][seed%3],18,(-.05,L*.42,.91)); r=np.random.default_rng(seed); b.rod((-.28,-L*.1,1.46),(-.28,L*.38,1.46),.008,BRS,5)
        for i in range(7): yy=-L*.08+i*L*.065; b.boxes([(-.27,yy,1.36-.03*(i%3))],[(.012,.03+.02*(i%2),.16+.06*(i%3))],[STL,WLT,COP,DK][i%4],bev=.003)
        for i in range(6): b.lathe([(.035,0),(.042,.05),(.042,.09),(.036,.092)],[CER,TEA,OCH,RSE][(i+seed)%4],12,(-.14,-L*.45+i*.11,.91))
def rugs(b,q,p,a,w,l,c=0): # a woven rug with bands and a fringe; it lies on the floor that itself lies a centimetre up
    with b.at((p[0],p[1],round(p[2],2)+.0125),Rz(a)):
        b.boxes([(0,0,.006)],[(w,l,.012)],QLT[c%6]); n=9; b.boxes([(0,-l/2+l*(i+.5)/n,.013) for i in range(n)],[(w-.06,l/n*.42,.003)],[QLT[(c+1+i%3)%6] for i in range(n)][0]); b.boxes([(0,-l/2+l*(i+.5)/n,.0145) for i in range(0,n,2)],[(w-.06,l/n*.16,.002)],QLT[(c+3)%6])
        q==0 and b.boxes([(-w/2+.04+(w-.08)*i/(int(w/.07)),s*(l/2+.04),.004) for i in range(int(w/.07)+1) for s in(1,-1)],[(.012,.09,.006)],QLT[3])
def quilt(b,q,p,a,w=1.6,c=0): # a bed with a quilt of squares, two pillows, a book left open
    with b.at(p,Rz(a)): # the head is at -y
        b.boxes([(0,.0,.20)],[(w+.10,2.10,.24)],WLT,bev=.02); b.boxes([(0,0,.42)],[(w,2.0,.22)],WHB,bev=.06); b.boxes([(0,-1.08,.62)],[(w+.14,.06,1.1)],WLT,bev=.02); b.col((0,0,.28),(w+.1,2.1,.56)); b.col((0,-1.08,.6),(w+.14,.08,1.1)); n,m=(5,5); 
        for i in range(n):
            for j in range(m): b.boxes([(-w/2-.02+(w+.04)*(i+.5)/n,-.32+1.34*(j+.5)/m,.545)],[((w+.04)/n-.006,1.34/m-.006,.045)],QLT[(i*2+j*3+c+(i*j)%2)%6],bev=.014 if q==0 else 0)
        b.boxes([(0,-.44,.56)],[(w+.02,.22,.06)],WHB,bev=.02); [b.boxes([(s*w*.25,-.74,.60)],[(w*.42,.40,.16)],[WHB,QLT[c%6]][s<0],bev=.06,R=[Rz(s*.08)@Rx(-.18)]) for s in(1,-1)]; [b.boxes([(s*(w/2+.02),.35,.40)],[(.03,1.36,.26)],QLT[(c+1)%6],bev=.01) for s in(1,-1)]
def drapes(b,q,p0,p1,z0,z1,m,open_=.25,seed=0): # two curtains, pushed aside
    p0,p1=A(*p0),A(*p1); L=float(np.linalg.norm(p1-p0)); d=(p1-p0)/L; a=math.atan2(d[1],d[0]); n=(26,8)[q>0]
    with b.at((*p0,0),Rz(a)):
        b.rod((-.1,0,z1+.03),(L+.1,0,z1+.03),.018,BRZ,8)
        for s in(0,1): u=np.linspace(0,1,n); x=u*L*open_ if s==0 else L-u*L*open_; y=.05*np.sin(u*(9+seed%3)*2.1+s); P=np.stack([np.column_stack([x,y,np.full(n,z1)]),np.column_stack([x+.02*np.sin(u*7),y*1.5,np.full(n,z0)])],1); b.sheet(P,m,None,True,fix=1); b.sheet(P,m,None,True,flip=True,fix=1)
def mat_(b,q,p,a,c=0): # a doormat, boots, sometimes an umbrella
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.012)],[(.55,.90,.024)],['PLAIN_6b5238_.95','PLAIN_4b5a4a_.95','PLAIN_7a4a3a_.95'][c%3],bev=.006)
        if q==0: b.boxes([(-.10,.66+.11*i,.06) for i in(0,1)],[(.27,.095,.12)],CLO[(c*3)%10],bev=.03); c%3==0 and (b.lathe([(.10,0),(.11,.44),(.105,.44)],COP,16,(-.1,-.66,0)),b.rod((-.1,-.66,.05),(-.06,-.62,.86),.02,CLO[(c+4)%10],6)); c%4==1 and b.boxes([(-.1,-.68,.20)],[(.36,.30,.4)],WLT,bev=.01)
def homedoor(b,q,p,a,k,name,c=0): # the door of a home that stays shut; one may knock
    with b.at(p,Rz(a)):
        b.boxes([(-.05,0,1.10)],[(.10,1.06,2.20)],[TEA,'PLAIN_8f3f34_.6',GRV,'PLAIN_c9983a_.6',NVY,'PLAIN_7d8f6a_.6'][c%6],bev=.01); b.boxes([(-.03,s*.58,1.14) for s in(1,-1)]+[(-.03,0,2.28)],[(.16,.10,2.28)]*2+[(.16,1.26,.10)],WLT); b.col((-.05,0,1.15),(.16,1.3,2.3)); fx(b,'use',(.75,0,0),pi,'knock',k)
        if q==0: b.boxes([(.005,0,1.52)],[(.012,.50,.62)],GLB,bev=.004); b.rod((.03,.40,1.02),(.03,.40,1.18),.012,BRS,8); b.lathe([(.035,0),(.035,.012),(0,.012)],BRS,14,(.0,.40,1.10),R=Ry(pi/2)); mat_(b,q,(.55,0,0),0.,c)
    with b.at(p,Rz(a)): plate(b,q,(.02,-.95,1.62),0.,.52,.17,'label',name,WLT); c%2 and pot(b,q,(.25,-1.05,0),['fern','bigleaf'][c%4//2],.45,c,c) if q<2 else None
def own(b,p,a,*v): fx(b,'use',p,a,'own',*v) # a thing in one's own flat that does something
def patchwork(b,q,p,a,w,h,n=8,seed=0): # a quilt on a wall: everybody in the house has sewn a square
    with b.at(p,Rz(a)):
        r=np.random.default_rng(seed); m=max(1,round(n*h/w)); s=w/n; K=QLT+CLO[:6]; b.boxes([(.02,0,h/2)],[(.03,w+.10,h+.10)],QLT[0]); b.rod((.05,-w/2-.15,h+.08),(.05,w/2+.15,h+.08),.022,OAK,8)
        for i in range(n):
            for j in range(m):
                y,z=-w/2+s*(i+.5),h/m*(j+.5); k=int(r.integers(5)); c0,c1=K[int(r.integers(len(K)))],K[int(r.integers(len(K)))]; b.boxes([(.042,y,z)],[(.018,s-.012,h/m-.012)],c0,bev=.006 if q==0 else 0)
                if q: continue
                if k==0: b.disc((.053,y,z),s*.32,c1,18,Ry(pi/2))
                elif k==1: b.poly([(.053,y-s*.44,z-s*.44),(.053,y+s*.44,z-s*.44),(.053,y+s*.44,z+s*.44)],c1)
                elif k==2: b.boxes([(.052,y,z+(t-1)*s*.28) for t in range(3)],[(.004,s*.86,s*.13)],c1)
                elif k==3: b.poly([(.053,y,z-s*.42),(.053,y+s*.42,z),(.053,y,z+s*.42),(.053,y-s*.42,z)],c1)
                else: [b.boxes([(.052,y+dy*s*.22,z+dz*s*.22)],[(.004,s*.40,s*.40)],c1) for dy,dz in((1,1),(-1,-1))]
def bunting(b,q,p0,p1,n=18,sag=.5,seed=0): # a string of small flags
    p0,p1=A(*p0),A(*p1); t=np.linspace(0,1,n+1)[:,None]; P=p0+(p1-p0)*t; P[:,2]-=sag*4*(t*(1-t))[:,0]; b.rods(P[:-1],P[1:],.006,DK,4)
    if q<2:
        for i in range(n): a_,c_=P[i]*.86+P[i+1]*.14,P[i]*.14+P[i+1]*.86; d=(a_+c_)/2-A(0,0,.30); m=QLT[(i*5+seed)%6]; b.add([a_,c_,d],[[0,1,2]],np.zeros((3,2)),m); b.add([a_,c_,d],[[2,1,0]],np.zeros((3,2)),m)
def herbs(b,q,p0,p1,n=9,seed=0): # bunches hung up to dry, a braid of garlic between them
    p0,p1=A(*p0),A(*p1); b.rod(p0,p1,.018,OAK,8)
    if q: return
    r=np.random.default_rng(seed)
    for i in range(n):
        p=p0+(p1-p0)*(i+.5)/n; k=i%4; c=['PLAIN_6d7f4a_.9','PLAIN_8a7fa8_.9','PLAIN_a58a4a_.9','PLAIN_efe6d6_.7'][k]; b.rod(p,p-A(0,0,.10),.004,WDK,4)
        if k==3: [b.lathe([(.032*math.cos(u),.032*math.sin(u)) for u in(-1.2,-.3,.6,1.4)],c,9,tuple(p-A(.02*(j%2*2-1),.02*((j//2)%2*2-1),.12+.045*j)),sharp=False) for j in range(8)]
        else:
            for j in range(9): a_=j*2.4; L=r.uniform(.24,.40); e=p+A(.07*math.cos(a_),.07*math.sin(a_),-.10-L); b.rod(p-A(0,0,.08),e,.0035,c,4); b.lathe([(.022,0),(.030,.05),(0,.12)],c,6,tuple(e),sharp=False)
def pans(b,q,p0,p1,n=7): # copper over the stove
    p0,p1=A(*p0),A(*p1); b.rod(p0,p1,.016,STEEL,8)
    if q: return
    for i in range(n): p=p0+(p1-p0)*(i+.5)/n; r_=.10+.03*(i%3); b.rod(p,p-A(0,0,.22),.008,DK,6); b.lathe([(0,-.02),(r_*.9,-.02),(r_,.04),(r_*.94,.04),(r_*.86,-.006),(0,-.006)],[COP,STL,COP][i%3],20,tuple(p-A(0,0,.22+r_)),R=Rx(pi/2)@Ry(0))
def painted(b,p0,p1,z,F,off=.012): # a picture painted straight on a wall: F a list of (colour, [(u 0..1, height)...]); seen from the right hand side of the way
    p0,p1=A(*p0),A(*p1); d=p1-p0; L=np.linalg.norm(d); a=math.atan2(d[1],d[0])
    with b.at((p0[0],p0[1],z),Rz(a)):
        for i,(m,P) in enumerate(F): P=[(u*L,-off-.0015*i,h) for u,h in P]; n_=np.cross(np.subtract(P[1],P[0]),np.subtract(P[2],P[0])); b.poly(P if sum((P[j][0]*P[(j+1)%len(P)][2]-P[(j+1)%len(P)][0]*P[j][2]) for j in range(len(P)))>0 else P[::-1],m)
def hills(h0,h1,n,seed,k=.35): # the outline of hills, as a closed shape
    r=np.random.default_rng(seed); f=r.uniform(1.5,5.,3); g=r.uniform(0,6,3); u=np.linspace(0,1,n); v=h0+(h1-h0)*(.5+.5*(np.sin(u*f[0]*3+g[0])*.6+np.sin(u*f[1]*4+g[1])*.28+np.sin(u*f[2]*7+g[2])*.12)); return [(0.,0.),(1.,0.)]+[(float(a),float(c)) for a,c in zip(u[::-1],v[::-1])]
def round_(u,h,r,L,n=22): return [(u+r/L*math.cos(t),h+r*math.sin(t)) for t in np.arange(n)*2*pi/n] # a circle for painted()
def wallbars(b,q,p,a,n=3): # ladders on a wall to hang from
    with b.at(p,Rz(a)):
        b.boxes([(.06,-.45*n+.9*i,1.35) for i in range(n+1)],[(.12,.05,2.7)],ASH,bev=.006 if q==0 else 0); q<2 and [b.rods([(.10+.05*(j==12),-.45*n+.9*i,.22+.20*j) for i in range(n)],[(.10+.05*(j==12),-.45*n+.9*(i+1),.22+.20*j) for i in range(n)],.018,OAK,(7,4)[q]) for j in range(13)]; b.col((.08,0,1.35),(.18,.9*n+.06,2.7))
def kettles(b,q,p,a,n=7): # kettlebells in a row, from small to heavy
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.10)],[(.42,.36*n+.1,.05)],STEEL,bev=.01); b.boxes([(0,s_*(.18*n-.05),.04) for s_ in(1,-1)],[(.36,.06,.08)],DK); b.col((0,0,.2),(.42,.36*n+.1,.4))
        for i in range(n):
            y=-.18*n+.18+.36*i; r_=.075+.011*i; c=HU[i%8]; b.lathe([(r_*.55,0),(r_*.95,r_*.45),(r_,r_),(r_*.86,r_*1.5),(r_*.4,r_*1.9),(0,r_*1.95)],DK,(16,8)[q],(0,y,.125),sharp=False); b.lathe([(r_*1.004,r_*.86),(r_*1.012,r_),(r_*.995,r_*1.14)],c,(16,8)[q],(0,y,.125)); t=np.linspace(0,pi,(9,5)[q]); P=np.column_stack([0*t,y+r_*.62*np.cos(t),.125+r_*1.6+r_*1.0*np.sin(t)]); b.rods(P[:-1],P[1:],.014,DK,6)
def balls(b,q,p,a,n=5): # heavy balls on a leaning rack
    with b.at(p,Rz(a)):
        b.boxes([(0,s_*.42,.80) for s_ in(1,-1)],[(.05,.05,1.6)],STEEL); b.boxes([(-.12,s_*.42,.03) for s_ in(1,-1)],[(.5,.06,.06)],STEEL); b.col((0,0,.8),(.4,.9,1.6)); b.rods([(.10,-.42,.24+.28*i) for i in range(n)]+[(-.08,-.42,.24+.28*i) for i in range(n)],[(.10,.42,.24+.28*i) for i in range(n)]+[(-.08,.42,.24+.28*i) for i in range(n)],.012,STL,6)
        for i in range(n): [(b.lathe([(.125*math.cos(u),.125*math.sin(u)) for u in np.linspace(-1.5,1.5,(11,6)[q])],[RSE,TEA,OCH,GRV,NVY][i%5],(18,8)[q],(.01,y,.345+.28*i),sharp=False),q==0 and b.lathe([(.1262*math.cos(u),.1262*math.sin(u)) for u in(-.16,0,.16)],DK,18,(.01,y,.345+.28*i),sharp=False)) for y in(-.24,.06)] if i<4 else None
def aquarium(b,q,p,a,L=2.4,h=1.05,d=.62): # a tank on its chest, weed, stones; the game lets fish swim in it
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.36)],[(d+.04,L+.04,.72)],ASH,bev=.012); q==0 and [b.boxes([(d/2+.024,y,.36)],[(.006,.012,.66)],DK) for y in np.linspace(-L/2+.6,L/2-.6,3)]; b.boxes([(0,0,.75)],[(d,L,.05)],DK); b.boxes([(0,0,.75+h+.05)],[(d+.03,L+.03,.10)],ASH,bev=.01); b.boxes([(0,0,.75+h-.006)],[(d*.4,L*.9,.012)],'EMIT_d8f4ff_2.2'); b.col((0,0,.95),(d+.04,L+.04,1.9))
        b.boxes([(0,0,.75+h/2)],[(d,L,h)],'GLASS_clear'); b.boxes([(0,0,.81)],[(d-.04,L-.04,.07)],SANDM); b.boxes([(-d/2+.02,0,.75+h/2)],[(.01,L-.04,h-.02)],'EMIT_0f4a5c_.55')
        if q<2:
            g=np.random.default_rng(5); [(lambda r_: b.lathe([(r_,0),(r_*.8,r_*.6),(0,r_*.9)],['PLAIN_6c726f_.8','PLAIN_8a7f6c_.8','PLAIN_4f5a5c_.8'][i%3],8,(g.uniform(-.18,.18),g.uniform(-L*.44,L*.44),.84),sharp=False))(.05+.09*g.random()) for i in range(13)]
            for i in range((34,12)[q]):
                x,y,H_=g.uniform(-.2,.2),g.uniform(-L*.46,L*.46),g.uniform(.25,h*.86); m=['PLAIN_3f8a4a_.6','PLAIN_7fae3a_.6','PLAIN_a8503a_.6'][i%7%3]; w_=.012+.01*g.random(); t=np.linspace(0,1,5); c=np.column_stack([x+.05*np.sin(t*4+i),y+.06*np.sin(t*3.2+i*2),.84+H_*t]); P=np.stack([c-A(0,w_,0)*(1-.8*t[:,None]),c+A(0,w_,0)*(1-.8*t[:,None])],1); b.sheet(P,m,None,True,fix=1); b.sheet(P,m,None,True,flip=True,fix=1)
def ribs(b,q,p,a): # a skeleton on a stand, with a scarf, because the room can be cold
    with b.at(p,Rz(a)):
        M='PLAIN_e9dfc8_.55'; b.boxes([(0,0,.03)],[(.5,.5,.04)],DK,bev=.015); b.rod((-.10,0,.04),(-.10,0,1.82),.012,STL,8); b.col((0,0,.9),(.36,.44,1.8))
        if q>1: return
        b.lathe([(.055,0),(.075,.05),(.088,.10),(.080,.16),(.045,.20),(0,.21)],M,(18,8)[q],(.02,0,1.56),sharp=False); b.boxes([(.075,0,1.545)],[(.07,.085,.045)],M,bev=.015); [b.lathe([(.021,0),(.016,.008),(0,.010)],BLK,10,(.098,s_*.034,1.655),R=Ry(pi/2)) for s_ in(1,-1)]; b.boxes([(.108,0,1.615)],[(.012,.016,.03)],BLK); b.boxes([(.110,-.030+.0085*i,1.566) for i in range(8)],[(.006,.007,.014)],W)
        b.rods([(0.02*math.sin(i*.35),0,.94+.045*i) for i in range(13)],[(0.02*math.sin(i*.35+.3),0,.968+.045*i) for i in range(13)],.020,M,8)
        for i in range(9): t=np.linspace(-pi*.93,pi*.93,(15,8)[q]); w_=.15-.0045*abs(i-5)**1.6; z_=1.46-.043*i; P=np.column_stack([.035+.10*np.cos(t)*(.85+.03*i),w_*np.sin(t),z_-.05*np.cos(t)]); b.rods(P[:-1],P[1:],.0075,M,5)
        b.boxes([(.125,0,1.30)],[(.016,.032,.20)],M,bev=.006); b.rods([(0.02,0,1.49)]*2,[(.01,s_*.19,1.47) for s_ in(1,-1)],.010,M,6); ringo(b,(.0,0,.93),.10,.026,M,Rx(.0)@Ry(.5),14)
        for s_ in(1,-1):
            J=[(.0,s_*.19,1.46),(.03,s_*.23,1.17),(.07,s_*.24,.93)]; K_=[(0,s_*.10,.90),(.02,s_*.105,.49),(.0,s_*.11,.08)]; b.rods(J[:-1],J[1:],.013,M,7); b.rods(K_[:-1],K_[1:],.017,M,7); [b.lathe([(.026*math.cos(u),.026*math.sin(u)) for u in(-1.4,-.5,.5,1.4)],M,9,c,sharp=False) for c in J+K_]; b.rods([J[2]]*5,[(.09+.01*(j%3),s_*(.225+.014*j),.80-.012*(2-abs(j-2))) for j in range(5)],.0055,M,5); b.boxes([(.05,s_*.11,.055)],[(.19,.065,.03)],M,bev=.012)
        t=np.linspace(0,2*pi,16); P=np.column_stack([.01+.075*np.cos(t),.085*np.sin(t),1.515+.01*np.sin(t*3)]); b.rods(P[:-1],P[1:],.030,RSE,8); b.boxes([(.10,.05,1.36)],[(.022,.085,.32)],RSE,bev=.008,R=[Rx(-.1)]); [b.boxes([(.1115,.05+.012*(1-j*.5),1.24+.06*j)],[(.002,.086,.018)],W,R=[Rx(-.1)]) for j in range(4)]
def sill_(b,q,p,a,L=3.,seed=0): # small things along a window: pots, a jar, a stone
    with b.at(p,Rz(a)):
        r=np.random.default_rng(seed); y=-L/2+.15
        while q<2 and y<L/2-.1:
            k=int(r.integers(4)); 
            if k<2: b.lathe([(.055,0),(.075,.11),(.065,.11)],CLAY[int(r.integers(5))],(12,7)[q],(0,y,0)); leafs(b,(0,y,.12),.20+.1*r.random(),int(r.integers(99)))
            elif k==2: b.lathe([(.04,0),(.05,.02),(.05,.12),(.03,.15),(.03,.18),(0,.18)],['PLAIN_8fb8c8_.1','PLAIN_c98b3a_.2','PLAIN_7fa08a_.15'][int(r.integers(3))],(14,7)[q],(0,y,0))
            else: b.lathe([(.06,0),(.07,.02),(.04,.05),(0,.055)],'PLAIN_9a9488_.8',(10,6)[q],(0,y,0),sharp=False)
            y+=r.uniform(.22,.48)
def figure_(b,q,p,k,w=1.05,h=1.25): # a picture of plain shapes in a frame, on a wall that looks along -x
    if q>1: return
    with b.at(p,Rz(-pi/2)): figure(b,w,h,k); b.boxes([(s_*(w/2+.02),.0,0) for s_ in(1,-1)],[(.04,.05,h+.08)],ASH); b.boxes([(0,0,s_*(h/2+.02)) for s_ in(1,-1)],[(w+.08,.05,.04)],ASH)
def skiff(b,q,p,a,L=4.4,W_=.62,D=.48): # a boat that is not ready: keel and ribs, planks on the lower half, clamps on the last one
    with b.at(p,Rz(a)):
        hw=lambda u: W_*(1-abs(2*u-1)**2.4)**.75*(1-.16*u); sh=lambda u: D+.20*abs(2*u-1)**2.2; kl=lambda u: .10*abs(2*u-1)**3.2 # half width, sheer and keel along the boat, u 0..1
        sec=lambda u,t: A(-L/2+L*u,hw(u)*math.sin(t*pi/2)**.8,kl(u)+(sh(u)-kl(u))*(1-math.cos(t*pi/2))**.9)
        U=np.linspace(.0,1,(25,11)[q] if q<2 else 5); K_=np.array([sec(u,0) for u in U]); b.rods(K_[:-1]-A(0,0,.03),K_[1:]-A(0,0,.03),.026,OAK,6)
        for sy in(1,-1):
            f=A(1,sy,1); G_=np.array([sec(u,1)*f for u in U]); b.rods(G_[:-1],G_[1:],.018,'MEGA_b08c62_.45_0_o',6)
            for i,t0 in enumerate((.02,.20,.37,.53,.68)[:5 if sy<0 else 4]):
                t1=t0+.185; S_=np.stack([np.array([sec(u,t0)*f+A(0,sy*.012*(i%2),0) for u in U]),np.array([sec(u,t1)*f+A(0,sy*.012*(i%2),0) for u in U])],1); m=['MEGA_d6bd95_.5_0_o','MEGA_c4a47a_.5_0_o'][i%2]; b.sheet(S_,m,None,True,fix=1); b.sheet(S_,m,None,True,flip=True,fix=1)
        if q<2:
            for u in np.linspace(.08,.92,(13,6)[q]): T_=np.linspace(-1,1,(13,7)[q]); P=np.array([sec(u,abs(t))*A(1,(1 if t>=0 else -1)*.97,1)+A(0,0,.012) for t in T_]); b.rods(P[:-1],P[1:],.013,OAK,5)
            b.boxes([(-.9,0,D*.72),(.7,0,D*.72)],[(.26,W_*1.72,.03)]*2,ASH,bev=.006); [b.rod(tuple(sec(u,.72)*A(1,1,1)+A(0,-.05,.05)),tuple(sec(u,.72)+A(0,.13,.05)),.010,[RSE,TEA][i%2],6) for i,u in enumerate((.2,.35,.5,.65,.8))]
            [b.rods([(x,-.55,-.62),(x,.55,-.62)],[(x,-.18,-.08),(x,.18,-.08)],.030,OAK,6) for x in(-1.3,1.3)]; b.boxes([(x,0,-.08) for x in(-1.3,1.3)],[(.12,.9,.09)]*2,OAK); b.boxes([(x,0,-.40) for x in(-1.3,1.3)],[(.05,.74,.05)]*2,OAK)
        b.col((0,0,-.05),(L*.9,1.2,1.1))
def loom(b,q,p,a): # a loom with half a blanket on it
    with b.at(p,Rz(a)):
        b.boxes([(sx*.62,sy*.80,.62+.18*(sx<0)) for sx in(1,-1) for sy in(1,-1)],[(.09,.09,1.24+.36*(sx<0)) for sx in(1,-1) for sy in(1,-1)],OAK); b.boxes([(0,s_*.80,.52) for s_ in(1,-1)],[(1.3,.07,.10)],OAK); b.boxes([(-.62,0,1.56),(.62,0,.16),(-.62,0,.16)],[(.08,1.6,.10)]*3,OAK); b.rods([(.62,-.78,.98),(-.62,-.78,.98),(.40,-.78,.60)],[(.62,.78,.98),(-.62,.78,.98),(.40,.78,.60)],.045,ASH,10); b.col((0,0,.8),(1.4,1.7,1.6))
        if q==0:
            b.rods([(.14,-.70+1.4*i/60,.985) for i in range(61)],[(-.62,-.70+1.4*i/60,.985) for i in range(61)],.0022,LIN,3); C_=[TEA,LIN,OCH,LIN,RSE,LIN]; x=.62
            for i in range(17): w_=.018+.022*((i*7)%5)/4; b.boxes([(x-w_/2,0,1.0)],[(w_,1.42,.012)],C_[i%6]); x-=w_
            b.boxes([(.02,0,1.10)],[(.03,1.46,.20)],ASH); b.rods([(.02,-.70+1.4*i/40,1.01) for i in range(41)],[(.02,-.70+1.4*i/40,1.19) for i in range(41)],.0025,STL,3); [b.boxes([(-.20-.10*k,0,1.10+.04*k)],[(.02,1.46,.26)],WDK) for k in range(2)]; [b.boxes([(.35+.02*k,-.30+.2*k,.10)],[(.6,.10,.03)],OAK,R=[Ry(.10*(k%2))]) for k in range(4)]
        bx_=.95; b.boxes([(1.10,0,.50)],[(.32,1.3,.05)],OAK,bev=.01); b.boxes([(1.10,s_*.55,.24) for s_ in(1,-1)],[(.28,.06,.48)],OAK)
def lathe_(b,q,p,a): # a wood lathe, shavings under it
    with b.at(p,Rz(a)):
        b.boxes([(0,-.85,.42),(0,.85,.42)],[(.5,.12,.84)]*2,'PLAIN_3f7a6a_.4',bev=.02); b.boxes([(0,0,.90)],[(.30,2.,.14)],STEEL,bev=.02); b.boxes([(0,-.78,1.12)],[(.34,.42,.36)],'PLAIN_3f7a6a_.4',bev=.04); b.boxes([(0,.72,1.08)],[(.22,.26,.28)],'PLAIN_3f7a6a_.4',bev=.03); b.lathe([(.03,-.5),(.06,-.47),(.075,-.3),(.04,-.22),(.07,-.1),(.05,.1),(.075,.24),(.035,.34),(.06,.44),(.03,.5)],OAK,(20,8)[q],(0,.02,1.16),R=Rx(pi/2),sharp=False); b.boxes([(.16,.05,1.08)],[(.05,.7,.05)],STL); b.rod((.16,.1,.92),(.16,.1,1.08),.022,STEEL,8); b.col((0,0,.65),(.5,2.1,1.3)); g=np.random.default_rng(3)
        q==0 and [ringo(b,(g.uniform(-.5,.9),g.uniform(-.8,.8),.018),.025+.02*g.random(),.004,ASH,Rz(6*g.random())@Rx(g.random()),8) for _ in range(46)]
def poster(b,q,p,a,k,title,w=1.15,h=1.7): # a sheet for a film nobody has made
    if q>1: return
    with b.at(p,Rz(a+pi/2)): figure(b,w,h-.30,k); b.boxes([(0,.004,-h/2+.02)],[(w,.008,.28)],BLK); b.boxes([(s_*(w/2+.02),0,-.14) for s_ in(1,-1)],[(.04,.05,h+.06)],BRS); b.boxes([(0,0,h/2-.13),(0,0,-h/2-.13)],[(w+.08,.05,.04)]*2,BRS)
    label(b,q,(p[0]+.012*math.cos(a),p[1]+.012*math.sin(a),p[2]-h/2+.02),a,title,w*.94,.22,BLK)
def nests(b,q,P): # cups of clay under the eaves, made by swallows
    for i,(x,y,z,a) in enumerate(P):
        with b.at((x,y,z),Rz(a)): u=np.linspace(0,1.45,(7,3)[q>0]); b.lathe([(.11*math.cos(t_),-.12*math.sin(t_)-.03) for t_ in u[::-1]]+[(.095,-.03),(.085,-.07),(0,-.09)],'PLAIN_6b5644_.95',(18,8)[q>0],(0,0,0),sharp=False)
# ---------------------------------------------------------------- the house
def waves_(z,n,k=1.): # the edge of a balcony: every floor a little further round than the one below
    t=np.arange(n)/n*2*pi; P=rr(40.,24.,7.,max(1,(n-8)//4+1),(0,-32.)) if False else ell(20.6,12.6,n,(0,-32.),p=3.6); o=.95+.85*np.sin(2*t+z*.16)+.45*np.sin(3*t-z*.11); c=P-A(0,-32.); r=np.linalg.norm(c,axis=1); return A(0,-32.)+c*((r+o*k)/r)[:,None]
def shell(q):
    b=Big(f'HMT_{q}',91); T0_=rr(40.,24.,5.,(6,3,2)[q],(0,-32.))
    b.poly([(-42,-50,.02),(42,-50,.02),(42,50,.02),(-42,50,.02)],PAV); b.cols.append(('box',(0,0,-.48),(84,100,1.),0))
    if q==2:
        for s in(1,-1): W_=rect(16.,64.,(s*32.,-2.)); wall(b,W_,.02,Z[3]+1.,'BLD_a9694c_8fa8ad_3.2_2.9_b' if s<0 else 'BLD_d9cfc0_9fb8bd_3.2_2.9_b'); b.poly(np.column_stack([W_,np.full(4,Z[3]+.9)]),LW)
        wall(b,T0_,.02,ZT,F3)
    else:
        HL=[ccw(h) for h in SH]; wa=ccw(A((WA_[0],WY_[0]),(WA_[1],WY_[0]),(WA_[1],WY_[1]),(WA_[0],WY_[1]))); wb=ccw(A((WB_[0],WY_[0]),(WB_[1],WY_[0]),(WB_[1],WY_[1]),(WB_[0],WY_[1]))); WT=STEEL
        slabh(b,U_,HL,Z[1],.45,PAV,LIN,CC); slabh(b,U_,HL+[wa],Z[2],.45,PAV,LIN,CC); slabh(b,U_,HL+[wb],Z[3],.6,'MEGA_9a8a76_.8_0_p',LIN,CC); well(b,*WA_,*WY_,Z[2],'xXY'); well(b,*WB_,*WY_,Z[3],'xXY')
        # ---- stairs and lifts
        for s in(1,-1): stair(b,q,(s*12.,GY+ST,Z[0]),-pi/2,Z[1]-Z[0],3.); stair(b,q,(s*16.4 if s>0 else -16.4,WY_[1]-.2,Z[2] if s>0 else Z[1]),-pi/2,(Z[3]-Z[2]) if s>0 else (Z[2]-Z[1]),2.5)
        for x,y in LF: lift(b,q,(x,y,Z[0]),pi/2,Z,['The court','First gallery','Second gallery','Roof gardens'],3.3)
        # ---- the wings, brick by brick
        for s in(1,-1):
            m=BRW if s>0 else BRK; xo,xi=s*XO,s*XI; w=lambda p,r: (p,r) if s>0 else (r,p)
            # outer side: to the lane between the houses. The inside lies towards the court
            for k in(0,1,2):
                z0,z1=Z[k],Z[k+1]-(.45 if k<2 else .6); big=[(u,u+2.6,.0 if k else .9,2.5 if k else 3.4,2,1) for u in(2.4,7.2,12.,17.6,22.4,27.2,33.,37.8,42.6,48.2,53.,57.8)]; G=[(64.-g[1],64.-g[0],*g[2:]) for g in big] if s<0 else big
                fac(b,q,*w((xo,YB),(xo,YF)),z0,z1,sorted(G),m,(('PLAIN_3f2a36_.95' if s>0 else PLW) if k==2 else PLS))
                k and q<2 and b.boxes([(xo+s*.9,YB+u+1.3,z0-.10) for u in(2.4,12.,22.4,33.,42.6,53.)]+[(xo+s*.9,YB+u+1.3+4.8,z0-.10) for u in()],[(1.8,3.6,.16)],CC,bev=.02 if q==0 else 0)
                if k:
                    for i,u in enumerate((2.4,12.,22.4,33.,42.6,53.)): # small balconies over the lane
                        y=YB+u+1.3; b.col((xo+s*.9,y,z0-.1),(1.8,3.6,.16)); rl(b,q,(xo+s*1.75,y-1.75),(xo+s*1.75,y+1.75),z0); rl(b,q,(xo+s*.2,y-1.75),(xo+s*1.75,y-1.75),z0); rl(b,q,(xo+s*.2,y+1.75),(xo+s*1.75,y+1.75),z0)
                        if q==0: pot(b,q,(xo+s*1.4,y-1.35,z0),['fern','agave','bigleaf','reed'][(i+k)%4],.5,i+k,i,False); (i+k)%2 and folded(b,q,(xo+s*1.74,y+.4,z0+1.12),0.,1.1,.5,i,2) if False else None
                # the side of the court: doors of homes open on the galleries
                if k==0: continue
            # back ends
            fac(b,q,*w((s*XI,YB),(s*XO,YB)) if s>0 else ((-XO,YB),(-XI,YB)),Z[0],Z[1]-.45,[(2.,4.4,1.2,3.4,2),(11.,13.4,1.2,3.4,2)],m); [fac(b,q,(s*XI,YB) if s>0 else (-XO,YB),(s*XO,YB) if s>0 else (-XI,YB),Z[k],Z[k+1]-(.45 if k<2 else .6),[(2.,4.4,.8,3.4,2),(6.8,9.2,.8,3.4,2),(11.6,14.,.8,3.4,2)],m) for k in(1,2)]
            # bands of cast stone where the floors are
            b.boxes([(xo+s*.05,-2.,Z[k]-.24) for k in(1,2)]+[(xo+s*.05,-2.,Z[3]-.1)],[(.44,64.4,.5),(.44,64.4,.5),(.5,64.4,.9)],CC,bev=.02 if q==0 else 0); b.boxes([(s*32.,YB-.05,Z[k]-.24) for k in(1,2)]+[(s*32.,YB-.05,Z[3]-.1)],[(16.4,.44,.5)]*2+[(16.4,.5,.9)],CC,bev=.02 if q==0 else 0)
        # ---- ground: shop windows towards the court, open corners in front
        front_(b,q,(-XI,-3.4),(-XI,YF),Z[0],4.9,'GREEN CORNER',(.28,.72),2.6,DK,2.1,6.4); front_(b,q,(-XI,YF),(-XO,YF),Z[0],4.9,'GREEN CORNER',(.5,),2.6,DK,2.1,6.4)
        front_(b,q,(-XI,YB+.2),(-XI,-4.6),Z[0],4.9,'THE LONG TABLE',(.3,.7),3.2,WDK,2.3,6.4); front_(b,q,(XI,YF),(XI,-3.4),Z[0],4.9,'THE KIND HAND',(.42,),2.6,STEEL,2.1,6.4); fac(b,q,(XO,YF),(XI,YF),Z[0],Z[1]-.45,[(1.6,7.,.9,3.6,3),(9.,14.4,.9,3.6,3)],BRW,PLW); front_(b,q,(XI,-4.6),(XI,YB+.2),Z[0],4.9,'HEAVY DAYS',(.3,.7),2.6,DK,2.1,6.4)
        [b.boxes([(s*XI,y,Z[1]/2-.2) for y in(-4.,)],[(.5,1.2,Z[1]-.4)],BRK if s<0 else BRW) for s in(1,-1)]; [b.col((s*XI,-4.,2.6),(.5,1.2,5.2)) for s in(1,-1)]
        # ---- first and second gallery: the doors
        D=lambda y,s,h=2.35,w=1.1:(y-w/2,y+w/2,0.,h)
        def side(s,k,doors,wins,m): # along the court wall of a wing, y counted from YB
            z0,z1=Z[k],Z[k+1]-(.45 if k<2 else .6); G=[(y-YB-w/2,y-YB+w/2,0.,h) for y,w,h in doors]+[(y-YB-w/2,y-YB+w/2,sl,h,max(1,round(w/1.2))) for y,w,sl,h in wins]
            if s<0: fac(b,q,(-XI,YB),(-XI,YF),z0,z1,sorted(G),m,PLS)
            else: fac(b,q,(XI,YF),(XI,YB),z0,z1,sorted([(64.-g[1],64.-g[0],*g[2:]) for g in G]),m,'PLAIN_3f2a36_.95' if k==2 else PLS)
        side(1,1,[(12.,1.3,2.45),(-6.,1.3,2.45)],[(16.5,3.4,.5,3.6),(23.,3.4,.5,3.6),(1.,2.6,.5,3.4),(-11.6,3.4,.5,3.6),(-21.,1.6,.9,2.5),(-30.,1.6,.9,2.5)],BRW)
        side(-1,1,[(12.,1.3,2.45),(-6.,2.4,2.6),(-26.,2.4,2.6)],[(16.5,3.4,.5,3.6),(23.,3.4,.5,3.6),(-11.,3.4,.4,3.8),(0.,3.4,.4,3.8),(-21.,2.6,.5,3.4),(-31.,2.6,.5,3.4)],BRK)
        side(1,2,[(10.,2.4,2.6)],[(-9.,1.6,.9,2.5),(-16.4,1.6,.9,2.5),(-23.,1.6,.9,2.5),(-30.,1.6,.9,2.5)],BRW); side(-1,2,[(10.,2.4,2.6)],[(16.,3.8,.3,4.2),(22.,3.8,.3,4.2),(5.4,2.6,.5,3.8),(-9.,1.6,.9,2.5),(-16.4,1.6,.9,2.5),(-23.,1.6,.9,2.5),(-30.,1.6,.9,2.5)],BRK)
        [sdoor(b,q,(s*(XI-.17*s*s),y,Z[k]),0. if s<0 else pi,w,h,0,W2,nm) for s,k,y,w,h,nm in((1,1,12.,1.3,2.45,'own'),(1,1,-6.,1.3,2.45,'ask:marsh'),(-1,1,12.,1.3,2.45,'ask:ilse'),(-1,1,-6.,2.4,2.6,''),(-1,1,-26.,2.4,2.6,''),(1,2,10.,2.4,2.6,''),(-1,2,10.,2.4,2.6,''))]
        # front ends of the wings: the best windows of the house
        for s in(1,-1):
            p,r=(s*XO,YF),(s*XI,YF); p,r=(p,r) if s>0 else ((-XI,YF),(-XO,YF)); fac(b,q,p,r,Z[1],Z[2]-.45,[(1.4,7.4,.0,4.6,4,2),(9.,10.5,0.,2.45),(11.2,14.6,.0,4.6,2,2)],BRW if s>0 else BRK); fac(b,q,p,r,Z[2],Z[3]-.6,[(1.4,14.6,.5,4.2,8,2)] if s<0 else [(2.,4.4,.9,2.9,2),(11.6,14.,.9,2.9,2)],BRW if s>0 else BRK); xd=(p[0]-9.75) if s>0 else (p[0]-9.75); sdoor(b,q,(xd,YF+.17,Z[1]),pi/2,1.5,2.45,0,W2,'own' if s>0 else 'ask:ilse')
            # the terrace in front of it, on four posts
            b.boxes([(s*32.,YF+1.95,Z[1]-.22)],[(16.,3.8,.34)],CC,bev=.03 if q==0 else 0); b.col((s*32.,YF+1.95,Z[1]-.2),(16.,3.8,.4)); [b.rod((s*32.+dx,YF+3.5,0),(s*32.+dx,YF+3.5,Z[1]-.3),.11,STEEL,12) for dx in(-7.4,-2.6,2.6,7.4)]; [b.col((s*32.+dx,YF+3.5,1.5),(.24,.24,3.)) for dx in(-7.4,-2.6,2.6,7.4)]; rl(b,q,(s*32.-7.9,YF+3.75),(s*32.+7.9,YF+3.75),Z[1]); [rl(b,q,(s*32.+dx,YF+.1),(s*32.+dx,YF+3.75),Z[1]) for dx in(-7.9,7.9)]; b.boxes([(s*32.,YF+.06,Z[k]-.24) for k in(1,2)]+[(s*32.,YF+.06,Z[3]-.1)],[(16.4,.44,.5)]*2+[(16.4,.5,.9)],CC,bev=.02 if q==0 else 0)
        # ---- rails and posts of the galleries
        for k in(1,2,3):
            z=Z[k]; [rl(b,q,(s*GX,GY),(s*GX,YF),z) for s in(1,-1)]; rls(b,q,(-GX,GY),(GX,GY),z,[(GX-13.5,GX-10.5),(GX+10.5,GX+13.5)] if k==1 else ()); [rl(b,q,(s*GX,YF),(s*(XI if k<3 else XO),YF),z) for s in(1,-1)]; [rl(b,q,(s*TX,YB),(s*(XI if k<3 else XO),YB),z) for s in(1,-1)]
            if k==3: [rl(b,q,(s*XO,YB),(s*XO,YF),z) for s in(1,-1)]
        PY=[-17.6,-9.6,-1.6,6.4,14.4,22.4,29.8]; 
        for s in(1,-1):
            [b.rod((s*(GX+.12),y,0),(s*(GX+.12),y,Z[3]-.5),.11,STEEL,(14,8)[q]) for y in PY]; [b.col((s*(GX+.12),y,1.5),(.24,.24,3.)) for y in PY]
            if q==0: # brackets, and wires for what climbs
                for y in PY: b.rods([(s*(GX+.12),y,z-1.) for z in Z[1:]],[(s*(GX+1.3),y,z-.45) for z in Z[1:]],.045,STEEL,8)
                for y in PY[1:-1:2]: b.rods([(s*GX,y+d,.1) for d in(-.5,0,.5)],[(s*GX,y+d,Z[3]) for d in(-.5,0,.5)],.006,MT,4); [leafs(b,(s*(GX-.06),y+.55*math.sin(j*2.1),.25+j*.42),.34+.1*((j*3)%4)/4,j+int(y)) for j in range(int(18+6*math.sin(y)))]
        [b.rod((x,GY+.12,0),(x,GY+.12,Z[3]-.5),.11,STEEL,(14,8)[q]) for x in(-8.,-2.8,2.8,8.)]; [b.col((x,GY+.12,1.5),(.24,.24,3.)) for x in(-8.,-2.8,2.8,8.)]
        nests(b,q,[(s*(GX+.9),y+.9,Z[1]-.47,0.) for s in(1,-1) for y in PY[:-1]]+[(x,GY-1.,Z[1]-.47,0.) for x in(-9.,-5.,5.,9.)]); q==0 and b.boxes([(s*(GX+1.3),y,Z[k]-.47) for s in(1,-1) for y in np.arange(-13.,29.,4.) for k in(1,2)],[(.10,1.6,.03)],WRM)
        # ---- the foot of the tower
        glasswall(b,q,(-TX,TF),(TX,TF),Z[0],Z[1]-.45,2.5,2,STEEL,.12,cut=[(TX-2.8,TX+2.8,2.9)]); [sdoor(b,q,(x,TF,Z[0]),pi/2,2.4,2.7) for x in(-1.4,1.4)]
        for k in(1,2): fac(b,q,(TX,TF),(-TX,TF),Z[k],Z[k+1]-(.45 if k<2 else .6),[(2.6,7.4,.6,3.6,4),(9.6,14.4,.6,3.6,4),(18.7,21.3,0.,2.7),(25.6,30.4,.6,3.6,4),(32.6,37.4,.6,3.6,4)],BRW); sdoor(b,q,(0,TF+.17,Z[k]),pi/2,2.6,2.7)
        glasswall(b,q,(-TX,TF),(TX,TF),Z[3],ZT-.6,2.5,2,STEEL,.12,cut=[(TX-1.5,TX+1.5,2.8)]); sdoor(b,q,(0,TF,Z[3]),pi/2,2.6,2.7)
        for s in(1,-1):
            p,r=((TX,TB),(TX,TF)) if s>0 else ((-TX,TF),(-TX,TB)); N_=lambda G:G if s>0 else [(24.-g[1],24.-g[0],*g[2:]) for g in G]
            for k in(0,1,2): fac(b,q,p,r,Z[k],Z[k+1]-(.45 if k<2 else .6),sorted(N_([(13.,15.4,1.,3.,2),(18.,20.4,1.,3.,2)])),BRW)
            fac(b,q,p,r,Z[3],ZT-.6,sorted(N_([(15.3,17.9,0.,2.7),(19.,22.,.5,3.4,2)])),BRW); sdoor(b,q,(s*(TX+.17),TB+16.6,Z[3]),0. if s>0 else pi,2.6,2.7)
        fac(b,q,(-TX,TB),(TX,TB),Z[0],Z[1]-.45,[(u,u+2.6,2.4,3.6,2) for u in(3.,10.,17.,24.,31.)],BRW,PLW); fac(b,q,(-TX,TB),(TX,TB),Z[1],ZT-.6,[(u,u+2.2,v,v+1.9,2) for u in(3.,10.,18.8,27.,34.)[:0] for v in(1.,)],BRW) if False else wall(b,A((-TX,TB-.3),(TX,TB-.3),(TX,TB),(-TX,TB)),Z[1]-.45,ZT,'BLD_d9cfc0_9fb8bd_3.2_2.9_b')
        slabh(b,rect(40.,24.,(0,-32.)),[],ZT,.6,RF,LIN); b.boxes([(0,YC,(Z[1]+Z[3]-.6)/2),(0,YC,(Z[3]+ZT-.6)/2)],[(40.,.2,Z[3]-.6-Z[1]),(40.,.2,ZT-.6-Z[3])],PLS); b.col((0,YC-.0,(Z[1]+ZT)/2),(40.,.24,ZT-Z[1]))
    # ---- the homes above: a tower whose balconies swing round it like the rings of a tree
    tower(b,q,T0_,ZT,HT,F3,led=None,fin=None,top=True,seed=7); n=(56,20,10)[q]; fl=np.arange(ZT,HT-1.,3.0667 if q<2 else 6.1333)
    for i,z in enumerate(fl):
        P=waves_(z,n); wall(b,P,z-.16,z+.04,W); ring(b,T0_ if len(T0_)==n else ell(19.6,11.6,n,(0,-32.),p=5.),P,z+.04,W2); ring(b,ell(19.6,11.6,n,(0,-32.),p=5.),P,z-.16,LIN,True)
        if q==0:
            Q_=off(P,-.10); c=np.vstack([Q_,Q_[:1]]); b.sheet(np.stack([np.column_stack([c,np.full(n+1,z+.10)]),np.column_stack([c,np.full(n+1,z+1.05)])],1),GL,None,False); b.rods(np.column_stack([c[:-1],np.full(n,z+1.08)]),np.column_stack([c[1:],np.full(n,z+1.08)]),.028,MT,4)
            for j in range(3): # somebody lives here
                t=(i*2.399+j*2.1)%(2*pi); k=int(t/(2*pi)*n)%n; p=P[k]*.965+A(0,-32.)*.035; g=(i*3+j)%5
                if g==0: b.boxes([(*p,z+.5)],[(.5,.5,.9)],'MEGA_3f6a2f_.95_0_v',bev=.1)
                elif g==1: clump(b,1,p[0],p[1],z+.1,.7,1.2)
                elif g==2: b.boxes([(*p,z+.62)],[(1.5,.05,.9)],QLT[(i+j)%6],R=[Rz(t+pi/2)])
                elif g==3: b.rod((*p,z),(*p,z+2.1),.03,MT,5); b.lathe([(1.1,2.0),(.6,2.25),(0,2.35)],QLT[(i+j)%6],10,(*p,z),sharp=False)
                else: b.boxes([(*p,z+.38)],[(1.2,.6,.06)],WLT,R=[Rz(t)])
        elif q==1 and i%3==0: [clump(b,2,*(P[int(((i*2.399+j*2.1)%(2*pi))/(2*pi)*n)%n]*.96+A(0,-32.)*.04),z+.1,.8,1.3) for j in range(2)]
    P=waves_(HT,n,1.1); wall(b,P,HT-.3,HT+1.,W); ring(b,ell(18.,10.,n,(0,-32.),p=4.),P,HT+1.,W2); q<2 and (b.rod((6,-34,HT),(6,-34,HT+9),.12,STEEL,8),b.boxes([(6,-34,HT+9.1)],[(.3,.3,.3)],RED))
    return b
# ---------------------------------------------------------------- the ground: what belongs to everybody
def strip_(b,q,x0,x1,y0,y1,z,n,m=WHT):
    if q==0: b.boxes([((x0+x1)/2,y0+(y1-y0)*(i+.5)/n,z-.014) for i in range(n)],[(x1-x0-.6,.12,.03)],m)
def track(b,q,p0,p1,z,n=5,m=WRM): # a rail with small lamps
    p0,p1=A(*p0),A(*p1); b.rod((*p0,z),(*p1,z),.02,DK,6)
    if q==0: P=[p0+(p1-p0)*(i+.5)/n for i in range(n)]; b.rods([(*p,z) for p in P],[(*p,z-.16) for p in P],.012,DK,5); [b.lathe([(.05,-.28),(.055,-.16),(.02,-.13),(0,-.13)],DK,12,(*p,z)) for p in P]; [b.disc((*p,z-.275),.045,m,12,Rx(pi)) for p in P]
@shop((0,-31,2.5),26)
def hall_(b,q): # the foot of the tower: letters, parcels, bicycles, the board where everything is written
    z=Z[0]
    if q==2: return
    floor_(b,-19.9,19.9,-43.9,-20.1,z,'MEGA_9c6a50_.55_0_t'); floor_(b,-3.4,3.4,-29.,-22.2,z+.006,'PLAIN_7a3f36_.95'); part(b,q,(-TX,YC),(TX,YC),z,5.4,[(3.,9.,2.9),(31.,37.,2.9)],PLS,PLW); [raft(b,q,(x,-28.),11.4,12.,z+4.3,z+5.38,OAK,WRM,.5) for x in(-11.4,11.4)]; raft(b,q,(0,-24.6),8.,7.,z+4.3,z+5.38,OAK,WRM,.5)
    # letter boxes: one for every door, brass, each with a flap
    with b.at((-10.,YC+.22,z)):
        b.boxes([(0,0,1.18)],[(4.6,.34,1.7)],WDK,bev=.02); b.col((0,0,1.1),(4.6,.4,1.9))
        if q==0: n=14; I=[(-2.1+i*.323,.42+j*.27) for i in range(n) for j in range(6)]; b.boxes([(x,.175,y) for x,y in I],[(.29,.02,.235)],BRZ_,bev=.006); b.boxes([(x,.188,y+.05) for x,y in I],[(.18,.006,.022)],DK); b.boxes([(x-.07,.19,y-.06) for x,y in I],[(.07,.006,.03)],LIN)
    fx(b,'use',(-10.,YC+1.1,z),-pi/2,'letter'); label(b,q,(-10.,YC+.14,z+2.4),pi/2,'Letters',1.6,.3,WDK); lockers(b,q,(10.,YC+.34,z),pi/2,9,4,.5,.5); label(b,q,(10.,YC+.14,z+2.5),pi/2,'Parcels',1.6,.3,WDK)
    # the board: notes on cork, held by pins
    with b.at((-6.2,-21.,z),Rz(-pi/2)):
        b.boxes([(0,s*1.25,1.1) for s in(1,-1)],[(.07,.07,2.2)],WLT); b.boxes([(0,0,1.45)],[(.05,2.5,1.3)],'PLAIN_a87f52_.95'); b.boxes([(0,0,2.12),(0,0,.78)],[(.08,2.6,.06)]*2,WLT); b.col((0,0,1.1),(.1,2.6,2.2)); fx(b,'use',(.9,0,0),pi,'notice')
        if q==0:
            r=np.random.default_rng(5)
            for i in range(26): y,w_=-1.1+2.2*((i*.618)%1),r.uniform(.15,.3); zz=.95+.95*r.random(); b.boxes([(.030+.001*(i%5),y,zz)],[(.003,w_,w_*r.uniform(.8,1.4))],[LIN,'PLAIN_f3dca0_.9','PLAIN_cfe3d2_.9','PLAIN_f0c9bb_.9','PLAIN_d3e0f0_.9'][i%5],R=[Rx(r.uniform(-.09,.09))]); b.lathe([(.012,0),(.014,.012),(0,.02)],HU[i%8],8,(.033,y,zz+w_*.4),R=Ry(pi/2))
    # bicycles behind, a row of them on hooks
    for i,x in enumerate(np.linspace(-18.4,-9.,7)): bike(b,q,(x,-41.6,z),pi/2,i)
    for i,x in enumerate(np.linspace(9.4,18.2,5)): bike(b,q,(x,-41.6,z),pi/2,i+3)
    [b.boxes([(x,-42.6,z+.30)],[(9.6,.08,.6)],STL) for x in(-13.7,13.8)]; label(b,q,(-14.,-43.84,z+2.),pi/2,'Bicycles. The blue ones are everybody\'s',4.4,.34,DK)
    # a corner to wait for somebody
    rugs(b,q,(14.4,-25.6,z+.012),0.,4.6,5.4,2); sofa(b,q,(17.6,-25.6,z),pi,3.,GRV); sofa(b,q,(14.4,-28.6,z),pi/2,2.4,RSE); table(b,q,(14.4,-25.6,z),.55,.42,WLT); standlamp(b,q,(18.2,-28.4,z)); books(b,q,(19.7,-31.8,z),pi,2.6,5,2.1,4); pot(b,q,(18.8,-22.2,z),'bigleaf',1.1,1,3); pot(b,q,(-18.8,-22.2,z),'palm',1.1,2,4); pot(b,q,(-5.6,-34.6,z),'fern',.9,0,7)
    desk(b,q,(-14.6,-28.,z),0.,3.2,WLT,MRB); npc(b,(-15.7,-28.,z),0.,'desk'); fx(b,'use',(-13.2,-28.,z),pi,'info'); label(b,q,(-19.9,-28.,z+2.9),0.,'House office',2.4,.36,WDK); wallart(b,q,(-19.9,-33.),(-19.9,-24.),z,3.4,3,'pfb',bay=2.9); [lampion(b,q,(x,y,z+4.),1.2,r=.34) for x,y in((-14.6,-28.),(14.4,-25.6),(0,-25.6))]; [bulb(b,(x,y,z+3.6)) for x,y in((-13,-28),(0,-26),(13,-27),(-13,-40),(13,-40))]
    with b.at((7.8,YC+.12,z)): b.boxes([(0,0,1.15)],[(1.3,.10,2.3)],STL); q==0 and b.boxes([(0,.055,1.15)],[(.012,.02,2.26)],DK); b.col((0,0,1.15),(1.4,.2,2.3)); label(b,q,(0,.10,2.62),pi/2,'Homes, floors 4 to 27. For those who live there',3.4,.26,DK); fx(b,'use',(0,.95,0),-pi/2,'knock','lift')
    birds(b,(0,-25.6,z+3.0,z+4.3),3.1,46,3); ringo(b,(0,-25.6,z+4.34),2.9,.03,OAK,np.eye(3),40); ringo(b,(0,-25.6,z+4.34),1.5,.03,OAK,np.eye(3),30)
    u=np.linspace(0,2*pi,(33,13)[q]); [b.boxes([(2.0*math.cos(v),-25.6+2.0*math.sin(v),z+.45)],[(.46,.42 if q==0 else 1.1,.07)],[GRV,TEA,OCH,RSE][int(i/8)%4],bev=.02 if q==0 else 0,R=[Rz(v)]) for i,v in enumerate(u[:-1]) if i%((8,3)[q])]; q==0 and b.boxes([(2.0*math.cos(v),-25.6+2.0*math.sin(v),z+.21) for v in u[:-1:4]],[(.34,.07,.42)],OAK,R=[Rz(v) for v in u[:-1:4]]); [fx(b,'seat',(2.0*math.cos(v),-25.6+2.0*math.sin(v),z+.49),v+pi) for v in u[2:-1:5]] if q==0 else None; [b.col((2.0*math.cos(v),-25.6+2.0*math.sin(v),z+.24),(.5,.9,.48),Rz(v)) for v in np.arange(8)*pi/4+.39]; palms(b,q,(0,-25.6,z),.8,.55,1,.62)
    patchwork(b,q,(0.,-43.98+7.9,z+1.1) if False else (-19.9,-38.6,z+1.1),0.,3.6,2.7,8,2); table(b,q,(8.6,-23.2,z),.6,.74,OAK); [chair(b,q,(8.6+1.0*math.cos(t),-23.2+1.0*math.sin(t),z),t+pi,OAK,[TEA,OCH,RSE][i]) for i,t in enumerate((.4,2.5,4.6))]; q==0 and [b.boxes([(8.6+.30*((i*.618)%1)*2-.30,-23.2+.28*((i*.382)%1)*2-.28,z+.746)],[(.05,.045,.005)],[LIN,TEA,'PLAIN_cfe3d2_.9','PLAIN_7fb0c8_.8'][i%4],R=[Rz(i*.7)]) for i in range(46)]
    npc(b,(-9.,-34.4,z),-pi/2,'look'); npc(b,(-6.6,-23.,z),pi/2,'look'); [chair(b,q,(x,-27.,z),a,WLT,OCH) for x,a in((-9.4,pi*.9),(-11.,0.))]
def bike(b,q,p,a,k=0): # a bicycle: two wheels, a frame, a basket
    with b.at(p,Rz(a)):
        c=['PLAIN_2f6fa8_.35','PLAIN_b8452f_.4','PLAIN_3a5a44_.4','PLAIN_d8a531_.4','PLAIN_dfe3e4_.35'][k%5]; n=(24,10)[q]; t=np.linspace(0,2*pi,n+1)
        for x in(-.52,.52): C=np.column_stack([x+.33*np.cos(t),0*t,.34+.33*np.sin(t)]); b.rods(C[:-1],C[1:],.018,RUB,6); q==0 and b.rods([(x,0,.34)]*12,[(x+.32*math.cos(j*pi/6),0,.34+.32*math.sin(j*pi/6)) for j in range(12)],.0025,STL,3)
        F_=[((-.52,0,.34),(-.12,0,.30)),((-.12,0,.30),(-.24,0,.80)),((-.52,0,.34),(-.22,0,.72)),((-.12,0,.30),(.36,0,.74)),((-.22,0,.72),(.34,0,.80)),((.34,0,.84),(.52,0,.34))]; b.rods([f[0] for f in F_],[f[1] for f in F_],.018,c,8); b.rods([(.34,0,.84),(.32,-.24,.98),(-.24,0,.78)],[(.32,0,.98),(.32,.24,.98),(-.25,0,.90)],.013,STL,6); b.boxes([(-.26,0,.92)],[(.24,.14,.05)],DK,bev=.02); b.col((0,0,.5),(1.5,.4,1.))
        if q==0 and k%2: b.boxes([(.58,0,.86)],[(.26,.32,.20)],'PLAIN_a98552_.9',bev=.02)
@shop((-32,13,2.5),25)
def grocer(b,q):
    """the corner shop: what grows in the Long Glasshouse, what the bakery did this morning, and string"""
    z=Z[0]; N_='Green Corner'
    if q==2: return
    floor_(b,-39.9,-24.,-3.9,29.9,z,'MEGA_d9d2c2_.3_0_t'); part(b,q,(-24.1,-4.),(-39.9,-4.),z,5.4,[],BRK,TIG,.3); ceil_(b,q,-39.9,-24.1,-3.8,29.9,z+5.36,LIN,9); track(b,q,(-34.,-2.),(-34.,28.),z+4.3,12); track(b,q,(-28.,-2.),(-28.,28.),z+4.3,12)
    [fruit(b,q,(x,y,z),a,2.8,i) for i,(x,y,a) in enumerate(((-26.6,25.4,0.),(-30.,25.4,pi),(-26.6,21.6,0.)))]; [shelf(b,q,(x,y,z),a,N_,i) for i,(x,y,a) in enumerate(((-25.4,25.4,pi),(-31.2,25.4,0.),(-25.4,21.6,pi)))]
    [rackS(b,q,(x,y,z),pi/2,N_,i+3,4.6,1.75,4,k,True) for i,(x,y,k) in enumerate(((-34.6,20.4,0),(-34.6,16.4,1),(-34.6,12.4,2),(-34.6,8.4,3)))]; [(cooler(b,q,(-39.2,y,z),0.,3.8,2.2),shelf(b,q,(-37.9,y,z),pi,N_,7+i)) for i,y in enumerate((21.,16.6,12.2,7.8))]
    # bread: an oven with a window, boards of loaves, a counter with a slate
    with b.at((-36.4,-1.6,z),Rz(pi/2)):
        b.boxes([(-1.6,0,1.1)],[(1.1,2.6,2.2)],STEEL,bev=.03); b.boxes([(-1.03,0,1.25)],[(.03,1.5,.8)],'EMIT_ffb060_1.1'); b.boxes([(-1.0,0,1.25)],[(.02,1.56,.86)],GL); b.boxes([(-1.0,0,.72)],[(.06,1.5,.05)],STL,bev=.01); b.col((-1.6,0,1.1),(1.1,2.6,2.2)); pastry(b,q,(.4,0,0),0.,2.2)
    books_=None
    with b.at((-32.6,-3.5,z),Rz(pi/2)):
        b.boxes([(0,0,1.1)],[(.5,2.4,.05)],WLT); [b.boxes([(0,0,.35+.42*i)],[(.5,2.4,.04)],WLT) for i in range(5)]; b.boxes([(0,s*1.2,1.1) for s in(1,-1)],[(.5,.05,2.2)],WLT); b.col((0,0,1.1),(.5,2.4,2.2))
        if q==0:
            r=np.random.default_rng(3)
            for i in range(5):
                for j in range(7): y=-1.02+j*.34; rr_=r.uniform(.07,.10); b.lathe([(rr_*math.cos(u),.07+.07*math.sin(u)) for u in np.linspace(-1.1,1.5,6)],['PLAIN_b9793f_.8','PLAIN_d19a58_.8','PLAIN_8f5a30_.85'][(i+j)%3],12,(0,y,.37+.42*i),sharp=False)
    shelf(b,q,(-32.6,-2.3,z),-pi/2,N_,11); label(b,q,(-34.6,-3.78,z+2.9),pi/2,'Bread, since four this morning',4.2,.36,WDK)
    till(b,q,(-27.4,4.,z),pi/2); till(b,q,(-27.4,7.4,z),pi/2); npc(b,(-27.4,2.9,z),pi/2,'till'); label(b,q,(-27.4,1.2,z+2.7),pi/2,'Take a basket, take your time',3.2,.3,DK)
    [raft(b,q,(-31.9,y),13.4,5.4,z+4.5,z+5.3,OAK,WHT,.5) for y in(4.6,24.)]; herbs(b,q,(-38.6,-3.3,z+3.9),(-34.6,-3.3,z+3.9),10,3)
    for i,y in enumerate((21.,16.6,12.2,7.8)): b.boxes([(-39.82,y,z+2.95)],[(.05,3.4,.70)],DK,bev=.01); label(b,q,(-39.78,y,z+2.95),0.,['Milk, cheese, eggs','From the glasshouse, this morning','Ready to eat tonight','From the canal and from the tanks'][i],3.2,.5,WDK)
    [(b.rods([(x,y,z+5.3)]*3,[(x+.2*math.cos(t),y+.2*math.sin(t),z+3.5) for t in(0,2.1,4.2)],.004,DK,3),b.lathe([(.06,0),(.20,.10),(.23,.24),(.22,.24),(.18,.12),(0,.08)],'PLAIN_a98552_.9',(18,8)[q],(x,y,z+3.3)),leafs(b,(x,y,z+3.5),.36,i)) for i,(x,y) in enumerate(((-28.4,20.),(-28.4,15.6),(-28.4,11.2)))]
    with b.at((-27.6,10.2,z)): # baskets to take
        [b.boxes([(0,0,.08+.10*i)],[(.44-.004*i,.32,.14)],'PLAIN_a98552_.9',bev=.02,R=[Rz(.05*math.sin(i*2.))]) for i in range(7)]; b.col((0,0,.4),(.46,.34,.8))
    with b.at((-24.9,13.6,z)): # flowers by the window
        for i in range(8): x,y=.2*(i%2),-1.5+i*.44; b.lathe([(.10,0),(.14,.34),(.13,.34)],STL,14,(x,y,.0)); q==0 and [(b.rod((x+.05*math.cos(j),y+.05*math.sin(j),.2),(x+.12*math.cos(j),y+.12*math.sin(j),.62+.05*(j%3)),.004,G_[1],4),b.lathe([(.0,.0),(.05,.03),(.035,.06),(0,.05)],HU[(i+j)%8],8,(x+.12*math.cos(j),y+.12*math.sin(j),.62+.05*(j%3)))) for j in range(7)]
        b.col((0.1,0,.2),(.5,3.6,.4))
    shelf(b,q,(-26.,13.6,z),0.,N_,12); [swags(b,q,-39.,-25.,y,z+4.9,.5,QLT[i%6],3,.35,i) for i,y in enumerate((2.,24.))] if False else None; [bulb(b,(x,y,z+4.)) for x,y in((-32,25),(-28,16),(-36,16),(-28,6),(-36,1))]; [npc(b,(x,y,z),a,'look') for x,y,a in((-32.6,25.2,0.),(-37.4,16.8,pi),(-33.4,14.4,pi/2),(-25.6,23.4,-pi/2))]; npc(b,(-35.,.6,z),pi/2,'fix')
    # outside under the gallery: what would not fit
    for i,y in enumerate((9.,17.5,26.)): crates(b,q,(-22.9,y,z),pi/2,4,i+2); q==0 and [pot(b,q,(-22.9,y+1.3+.5*j,z),['fern','brom','agave'][j%3],.35,j+i,j+i*3,False) for j in range(3)]
@shop((-32,-19,2.5),24)
def longtable(b,q):
    """the kitchen of the house: one table for twenty-eight, one pot for all"""
    z=Z[0]
    if q==2: return
    floor_(b,-39.9,-24.,-33.9,-4.2,z,OAK); ceil_(b,q,-39.9,-24.1,-33.8,-4.2,z+5.36,LIN,8); part(b,q,(-39.9,-4.16),(-24.1,-4.16),z,5.4,[],PLS,BRK,.02)
    with b.at((-30.6,-20.,z)): # the table, out of a single tree
        t=np.linspace(-7.,7.,(29,9)[q]); w=.62+.07*np.sin(t*.9)+.05*np.sin(t*2.3); P=np.vstack([np.column_stack([w,t]),np.column_stack([-w[::-1]*1.04,t[::-1]])]); b.prism(P,.70,.76,'MEGA_9a6a3e_.4_0_o',top='MEGA_9a6a3e_.4_0_o'); [b.prism(rect(.9,.16,(0,y)),0,.70,STEEL,top=STEEL) for y in(-5.6,0.,5.6)]; b.col((0,0,.38),(1.2,14.,.76))
        for s in(1,-1):
            b.boxes([(s*1.06,0,.44)],[(.34,13.4,.05)],WLT,bev=.012); b.boxes([(s*1.06,y,.21) for y in(-6.,-2.,2.,6.)],[(.28,.06,.42)],STEEL); b.col((s*1.06,0,.23),(.34,13.4,.46)); [fx(b,'seat',(s*1.06,y,.47),pi if s>0 else 0.) for y in np.linspace(-6.2,6.2,12)]
        if q==0:
            for i,y in enumerate(np.linspace(-6.2,6.2,12)):
                for s in(1,-1):
                    if (i*5+s)%4==0: continue
                    b.lathe([(.05,.0),(.11,.012),(.115,.018),(.05,.012),(0,.012)],[CER,TEA,OCH,'PLAIN_cfd8d2_.2'][(i+s)%4],20,(s*.40,y,.76)); b.lathe([(.032,0),(.036,.09),(.033,.09)],GLW,12,(s*.26,y+.16,.76)); b.boxes([(s*.42,y-.15,.765),(s*.42,y+.145,.765)],[(.18,.012,.004),(.18,.02,.004)],STL)
            for y in(-5.,-1.6,2.,5.4): b.lathe([(.07,0),(.10,.06),(.06,.17),(.075,.20)],CLAY[int(y)%5],16,(0,y,.76)); leafs(b,(0,y,.92),.3,int(y*3)%7); b.lathe([(.12,0),(.17,.07),(.165,.075),(0,.03)],WLT,20,(.02,y+1.2,.76)); [b.lathe([(.035*math.cos(u),.035*math.sin(u)+.035) for u in np.linspace(-1.5,1.5,5)],['PLAIN_c8402f_.5','PLAIN_d99a2f_.5','PLAIN_7fa03a_.5'][j%3],10,(.02+.07*math.cos(j*1.5),y+1.2+.07*math.sin(j*1.5),.80),sharp=False) for j in range(5)]
    [lampion(b,q,(-30.6,-20.+y,z+2.5),2.4,r=.30) for y in(-5.6,-2.8,0.,2.8,5.6)]
    rugs(b,q,(-30.6,-20.,z),0.,4.6,15.6,0); patchwork(b,q,(-33.4,-33.84,z+.9),pi/2,4.4,3.,9,7); [bunting(b,q,(-39.7,y,z+5.0),(-24.3,y+.6,z+5.0),22,.45,i) for i,y in enumerate((-8.,-16.,-24.))]; herbs(b,q,(-38.9,-8.2,z+3.0),(-38.9,-13.2,z+3.0),12,1); pans(b,q,(-36.,-14.6,z+2.6) if False else (-36.,-11.7,z+2.45),(-36.,-9.9,z+2.45),5); b.rods([(-36.,y,z+2.45) for y in(-11.7,-9.9)],[(-36.,y,z+5.3) for y in(-11.7,-9.9)],.008,STEEL,5)
    with b.at((-25.0,-12.6,z),Rz(pi)): # a long sill of herbs in the window
        b.boxes([(0,0,.62)],[(.42,6.4,.05)],OAK,bev=.01); b.boxes([(0,s*2.9,.30) for s in(1,0,-1)],[(.36,.06,.60)],OAK); b.col((0,0,.32),(.42,6.4,.64)); q<2 and [(b.lathe([(.07,0),(.10,.16),(.09,.16)],CLAY[i%5],12 if q==0 else 6,(0,-2.9+i*.45,.645)),leafs(b,(0,-2.9+i*.45,.80),.26,i*2)) for i in range(14)]
    with b.at((-24.6,-20.4,z),Rz(pi)): b.boxes([(-.02,0,1.62)],[(.04,3.4,.14)],OAK,bev=.01); q==0 and [(b.rod((.0,-1.5+i*.33,1.62),(.10,-1.5+i*.33,1.66),.012,BRS,6),i%4!=3 and garm(b,(.16,-1.5+i*.33,1.60),0.,(1,0,1,3)[i%4],(CLO+QLT)[(i*5)%16])) for i in range(10)]
    table(b,q,(-28.6,-28.4,z),.62,.74,OAK); [chair(b,q,(-28.6+1.05*math.cos(t),-28.4+1.05*math.sin(t),z),t+pi,OAK,[TEA,OCH,RSE,GRV][i]) for i,t in enumerate((.5,2.1,3.7,5.2))]; q==0 and (b.boxes([(-28.6,-28.4,z+.75)],[(.5,.5,.016)],WDK),[b.lathe([(.018,0),(.018,.008),(0,.01)],[BLK,CER][i%2],12,(-28.8+.055*(i%8),-28.6+.055*((i*3)%8),z+.758)) for i in range(22)])
    # the cooking: a hearth in the middle of the wall, a pot that two people lift
    kitch(b,q,(-39.5,-10.6,z),0.,5.2,'PLAIN_c9b48a_.6',TIO,1); kitch(b,q,(-39.5,-16.6,z),0.,4.,'PLAIN_c9b48a_.6',TIO,2)
    with b.at((-36.,-12.4,z)):
        b.boxes([(0,0,.45)],[(1.2,4.6,.84)],GRV,bev=.01); b.boxes([(0,0,.90)],[(1.34,4.8,.06)],MRB,bev=.01); b.col((0,0,.46),(1.3,4.7,.93)); fx(b,'use',(1.3,-.9,0),pi,'cafe','The Long Table'); fx(b,'tray',(.38,.1,.93),0.,'The Long Table')
        if q==0: b.lathe([(.30,0),(.33,.04),(.33,.40),(.345,.41),(.31,.41),(.30,.33),(0,.33)],COP,28,(0,-.9,.94)); b.disc((0,-.9,1.28),.30,'PLAIN_b5622f_.35',24); b.rod((.1,-.85,1.25),(.34,-.60,1.72),.012,WLT,6); b.boxes([(.1,.8,.945)],[(.42,.62,.03)],WLT,bev=.006); [b.lathe([(.03,0),(.035,.05),(.0,.16)],'PLAIN_d9772f_.6',8,(.06+.06*j,.66+.04*j,.965),R=Rx(pi/2)) for j in range(4)]; [b.lathe([(.05,0),(.06,.05),(.06,.09),(.055,.09)],CLAY[j%5],14,(-.3,1.3+j*.17,.93)) for j in range(5)]
    b.lathe([(.62,0),(.62,.30),(.20,.72),(.20,2.6)],COP,(30,12)[q],(-36.,-13.3,z+2.6),sharp=False); bulb(b,(-36.,-12.4,z+2.5))
    # games, letters, a piano nobody tunes
    books(b,q,(-39.6,-24.,z),0.,4.2,6,2.5,11); rugs(b,q,(-36.4,-28.6,z+.012),0.,5.,6.4,1); sofa(b,q,(-38.6,-28.6,z),0.,3.2,OCH); sofa(b,q,(-36.2,-32.2,z),pi/2,2.6,TEA); table(b,q,(-36.2,-28.8,z),.55,.42,WLT); standlamp(b,q,(-39.,-31.6,z)); pot(b,q,(-39.,-26.4,z),'bigleaf',.9,2,9)
    with b.at((-28.4,-31.6,z)): # a football table
        b.boxes([(0,0,.80)],[(1.5,.82,.22)],'PLAIN_2f4a3a_.5',bev=.02); b.boxes([(0,0,.915)],[(1.32,.64,.01)],'PLAIN_4f8a4a_.8'); b.boxes([(sx*.62,sy*.3,.35) for sx in(1,-1) for sy in(1,-1)],[(.07,.07,.7)],WLT); b.col((0,0,.5),(1.5,.9,1.)); q==0 and [(b.rod((x,-.72,.97),(x,.72,.97),.008,STL,6),b.boxes([(x,y,.955) for y in(-.2,0.,.2)],[(.03,.05,.09)],[HU[0],HU[5]][i%2])) for i,x in enumerate(np.linspace(-.52,.52,8))]
    with b.at((-25.2,-31.,z),Rz(pi)): b.boxes([(0,0,.62)],[(.55,1.5,1.24)],WDK,bev=.02); b.boxes([(.36,0,.70)],[(.24,1.44,.05)],WDK); b.boxes([(.37,0,.735)],[(.15,1.24,.02)],CER); q==0 and b.boxes([(.33,-.60+i*.0235,.75) for i in range(52) if i%7 not in(2,6)],[(.09,.012,.016)],BLK); b.col((.1,0,.62),(.8,1.5,1.24)); fx(b,'use',(.95,0,0),pi,'piano2'); stool(b,q,(.85,0,0),RSE)
    board_=None; wallart(b,q,(-39.86,-21.6),(-39.86,-18.8),z,3.4,9,'pf',bay=2.6); label(b,q,(-32.,-33.8,z+4.35),pi/2,'Soup at seven. Whoever washes up chooses the music',6.,.4,WDK); [npc(b,(x,y,z),a,r_) for x,y,a,r_ in((-34.9,-13.6,pi,'fix'),(-34.8,-11.2,pi,'fix'),(-28.4,-30.8,-pi/2,'look'),(-28.,-32.5,pi/2,'look'))]; [bulb(b,(x,y,z+4.)) for x,y in((-31,-25),(-31,-14),(-36,-29),(-37,-8),(-27,-31))]
@shop((32,13,2.5),25)
def clinic(b,q):
    """a doctor's rooms: wait, be looked at, be told that it is nothing"""
    z=Z[0]; x0,x1=24.,40.
    if q==2: return
    floor_(b,24.,39.9,-3.9,29.9,z,'MEGA_cfd9d4_.25_0_z'); part(b,q,(39.9,-4.),(24.1,-4.),z,5.4,[],BRW,PLW,.3); raft(b,q,(28.6,11.),8.2,16.,z+4.2,z+5.38,ASH,WHT,.42); ceil_(b,q,32.9,39.9,-3.8,29.9,z+3.4,LIN); b.boxes([(32.85,13.,z+4.4)],[(.1,33.6,2.)],PLW)
    part(b,q,(32.8,-3.8),(32.8,29.9),z,3.5,[(3.,4.3,2.4),(12.6,13.9,2.4),(22.6,24.2,2.4)],PLW,ASH); [part(b,q,(32.9,y),(39.9,y),z,3.5,[],PLW) for y in(5.2,14.6)]
    seats(b,q,(25.4,24.,z),0.,5,TEA); seats(b,q,(25.4,20.,z),0.,4,TEA) if False else None; [sofa(b,q,(x,y,z),a,2.2,m) for x,y,a,m in((27.6,28.4,-pi/2,GRV),(31.4,26.,pi,SND))]; table(b,q,(28.6,25.4,z),.5,.42,WLT); rug(b,q,(28.4,25.2,z),0.,5.4,5.,'PLAIN_8fb0a8_.95','PLAIN_a9c6be_.95'); [pot(b,q,(x,y,z),k,1.,c,s) for x,y,k,c,s in((25.,28.9,'palm',1,2),(32.,22.4,'bigleaf',3,5),(25.,6.4,'fern',0,8))]
    desk(b,q,(30.2,10.4,z),pi,4.2,ASH,MRB); npc(b,(31.3,10.4,z),pi,'desk'); fx(b,'use',(28.7,10.4,z),0.,'health'); label(b,q,(32.7,10.4,z+2.7),pi,'The Kind Hand. Nobody is in a hurry here',5.6,.4,W2)
    # the look inside: a bed that slides under a ring
    with b.at((36.4,22.4,z),Rz(pi/2)):
        b.boxes([(0,0,.42)],[(2.4,.74,.22)],W2,bev=.05); b.boxes([(0,0,.58)],[(2.2,.66,.10)],TEA,bev=.03); b.boxes([(-.3,0,.18)],[(1.2,.5,.36)],STL,bev=.03); b.col((0,0,.32),(2.4,.74,.64)); t=np.linspace(0,2*pi,(37,13)[q]); R0=np.column_stack([0*t,.98*np.cos(t),1.16+.98*np.sin(t)]); ring_=lambda ro,ri,w_,m: (b.sheet(np.stack([np.column_stack([0*t+dx,r_*np.cos(t),1.16+r_*np.sin(t)]) for dx,r_ in((-w_,ri),(-w_,ro),(w_,ro),(w_,ri),(-w_,ri))],1),m,None,False,away=(0,0,1.16) if False else None))
        ring_(1.12,.80,.30,W2); q==0 and [b.rods(np.column_stack([0*t[:-1]+dx,.86*np.cos(t[:-1]),1.16+.86*np.sin(t[:-1])]),np.column_stack([0*t[1:]+dx,.86*np.cos(t[1:]),1.16+.86*np.sin(t[1:])]),.014,'EMIT_9fe2ff_2',6) for dx in(-.31,.31)]; b.col((0,1.05,1.1),(.6,.3,2.3)); b.col((0,-1.05,1.1),(.6,.3,2.3)); b.col((0,0,2.2),(.6,2.3,.3)); fx(b,'use',(-.6,-1.1,0),pi/2,'scan')
    plate(b,q,(39.84,22.6,z+1.8),pi,2.4,1.35,'body',0); desk(b,q,(34.2,27.8,z),-pi*.5,1.8,ASH,MRB); label(b,q,(32.7,19.6,z+2.72),pi,'Look inside',1.8,.28,W2); label(b,q,(32.7,9.4 if False else 7.4,z+2.72),pi,'Doctor Sorrel',1.8,.28,W2) if False else None
    for y,k in((9.9,0),(.6,1)): # two rooms to talk in
        table(b,q,(36.6,y,z),.62,.74,ASH); chair(b,q,(35.6,y-.4,z),.3,ASH,TEA); chair(b,q,(37.7,y,z),pi,ASH,OCH); couch(b,q,(38.9,y+2.8,z),pi/2) if k==0 else couch(b,q,(38.9,y+2.6,z),pi/2); frame_(b,q,(39.86,y-.6,z+1.9),pi,1.,1.2,k+4); pot(b,q,(33.7,y-2.9,z),'fern',.7,k,k+2); lampion(b,q,(36.6,y,z+2.4),1.,r=.26); npc(b,(38.7,y-1.2,z),pi*.9,'nurse'); plate(b,q,(32.9,y+1.8,z+1.7),0.,.9,1.2,'eye',k)
    # medicines
    with b.at((30.8,-.6,z),Rz(pi)):
        desk(b,q,(1.6,0,0),0.,3.4,ASH,MRB); b.boxes([(-.8,0,1.2)],[(.4,5.,2.4)],W2); b.col((-.8,0,1.2),(.5,5.,2.4)); q==0 and [goods_(b,x=0,h=0,z=0,i=0) for _ in()]; 
        if q==0:
            r=np.random.default_rng(8)
            for i in range(6):
                b.boxes([(-.5,0,.34+.36*i)],[(.24,4.9,.02)],STL); y=-2.35
                while y<2.3: w_=r.uniform(.07,.16); hh=r.uniform(.09,.24); b.boxes([(-.49,y+w_/2,.35+.36*i+hh/2)],[(.14,w_*.9,hh)],['PLAIN_dfe8e4_.5','PLAIN_7fb0a0_.5','PLAIN_d99a7a_.5','PLAIN_8aa8c8_.5','PLAIN_f0e6c8_.5'][int(r.integers(5))]); y+=w_+r.uniform(0,.03)
    H_=['PLAIN_b7d3ca_.9','PLAIN_8fbcae_.9','PLAIN_5f9a8c_.9','PLAIN_3f7f78_.9']; L_=9.4
    painted(b,(32.72,29.8),(32.72,20.5),z,[('PLAIN_e9efe6_.9',[(0,0),(1,0),(1,3.4),(0,3.4)]),('PLAIN_f2cf8a_.9',round_(.66,2.45,.46,9.3)),*[(H_[i],hills(.5-.1*i+.9*(3-i)/3,1.2-.2*i+1.*(3-i)/3,26,i+3)) for i in range(4)]])
    painted(b,(32.72,18.7),(32.72,13.2),z,[('PLAIN_e9efe6_.9',[(0,0),(1,0),(1,3.4),(0,3.4)]),*[(H_[i],hills(.4-.1*i+.8*(3-i)/3,1.-.2*i+.9*(3-i)/3,22,i+13)) for i in range(4)]]); [figure_(b,q,(32.69,y,z+2.35),k) for y,k in((17.4,3),(15.9,8),(14.4,15))]
    wallart(b,q,(32.70,8.6),(32.70,.7),z+.12,3.1,31,'msp',bay=2.6); aquarium(b,q,(25.,17.4,z),0.,3.); fx(b,'tank',(25.,17.4,z+.84),0.,.46,2.8,.86) if q==0 else None; fx(b,'use',(26.1,17.4,z),pi,'tank') if q==0 else None
    for i,(m,y0_,y1_,x_) in enumerate((('PLAIN_3f8f9a_.6',29.,19.6,29.4),('PLAIN_d9843f_.6',29.,9.45,29.7),('PLAIN_7a9a3f_.6',29.,-.15,30.0))): b.boxes([(x_ if i==0 else x_,(y0_+y1_)/2,z+.0165)],[(.14,y0_-y1_,.006)],m); b.boxes([((x_+32.8)/2,y1_,z+.0165)],[(32.8-x_+.14,.14,.006)],m) if i<1 else None # lines on the floor to follow
    with b.at((27.4,21.8,z)): # a table for small patients: wire, beads, blocks
        b.lathe([(.05,0),(.42,.02),(.42,.05),(.05,.07),(.05,.40),(.44,.42),(.46,.46),(0,.46)],ASH,(26,10)[q]); b.col((0,0,.24),(.9,.9,.48))
        if q==0:
            for j,c in enumerate((RSE,TEA,OCH)):
                t=np.linspace(0,1,26); P=np.column_stack([-.28+.56*t,-.16+.16*j+.06*np.sin(t*9+j*2),.46+.34*np.sin(t*pi)+.07*np.sin(t*14+j)*np.sin(t*pi)]); b.rods(P[:-1],P[1:],.006,c,5); [b.lathe([(.026*math.cos(u),.026*math.sin(u)) for u in(-1.4,-.5,.5,1.4)],HU[(j*3+i)%8],9,tuple(P[5+4*i]),sharp=False) for i in range(4)]
    [b.lathe([(.20,0),(.24,.06),(.24,.28),(.20,.34),(0,.35)],m,(20,8)[q],(27.4+.9*math.cos(t_),21.8+.9*math.sin(t_),z),sharp=False) for t_,m in((.4,OCH),(2.3,RSE),(4.2,GRV))]
    standlamp(b,q,(31.9,28.9,z)); ribs(b,q,(39.3,12.8,z),pi); sill_(b,q,(39.72,10.4,z+1.02),0.,2.6,4)
    for y,k in((9.9,0),(.6,1)): # cupboards, a basin and a curtain in the two rooms
        with b.at((39.55,y-2.9,z),Rz(pi)): b.boxes([(0,0,.43)],[(.58,2.,.86)],W2,bev=.01); b.boxes([(0,0,.885)],[(.62,2.06,.05)],MRB,bev=.008); b.boxes([(.296,-.5+.5*i,.44) for i in range(3)],[(.008,.47,.78)],['PLAIN_c5d8d0_.5'][0],bev=.004); b.lathe([(.20,0),(.21,-.01),(.17,-.10),(0,-.12)],CER,(20,8)[q],(.02,-.5,.915)); b.rod((-.22,-.5,.91),(-.22,-.5,1.18),.014,STL,8); b.rod((-.22,-.5,1.18),(-.04,-.5,1.18),.012,STL,8); b.col((0,0,.45),(.6,2.,.9)); q==0 and [b.lathe([(.035,0),(.035,.15),(.012,.17),(.012,.20)],['PLAIN_9fd0c0_.3','PLAIN_f0e0b0_.3','PLAIN_e0e6e8_.3'][i],12,(-.1,.25+.16*i,.91)) for i in range(3)]; b.boxes([(-.1,0,1.75)],[(.36,2.,.62)],W2,bev=.008); b.boxes([(.084,-.5+.5*i,1.75) for i in range(3)],[(.006,.47,.56)],'PLAIN_c5d8d0_.5')
        b.rod((37.6,y+1.5,z+2.5),(39.85,y+1.5,z+2.5),.012,STEEL,6); u_=np.linspace(0,1,(25,9)[q]); S_=np.array([[(37.7+.75*a_,y+1.5+.05*math.sin(a_*30),z+v) for v in(.25,2.48)] for a_ in u_]); b.sheet(S_,GRV,None,True,fix=1); b.sheet(S_,GRV,None,True,flip=True,fix=1); rugs(b,q,(35.4,y-.2,z),0.,2.,2.8,k+2)
    [b.boxes([(33.0,y_,z+h_)],[(.02,.5,.36)],[LIN,'PLAIN_d3e6df_.9'][i%2]) for i,(y_,h_) in enumerate(((21.2,1.6),(21.9,1.7),(21.3,2.1)))]
    shelf(b,q,(28.1,-.6,z),0.,'The Kind Hand',0); npc(b,(30.3,-.6,z),pi,'till'); label(b,q,(31.2,-.6,z+2.9),pi,'Medicines',2.2,.34,W2); [bulb(b,(x,y,z+h)) for x,y,h in((28,24,4.),(28,14,4.),(28,3,4.),(36.4,22,2.9),(36.4,10,2.9),(36.4,1,2.9))]; [npc(b,(x,y,z),a,'look') for x,y,a in((28.2,13.4,-.8),(27.2,-1.,0.))]
@shop((32,-19,2.5),24)
def gym(b,q):
    """Heavy Days: for bones that have been weightless too long"""
    z=Z[0]
    if q==2: return
    floor_(b,24.,39.9,-33.9,-4.2,z,'PLAIN_3a4044_.9'); duct(b,q,(31.,-33.,z+4.7),(31.,-5.,z+4.7),.34); [raft(b,q,(28.,y),6.,5.4,z+4.3,z+5.2,'PLAIN_6d7a7c_.6',WHT,.5) for y in(-28.,-19.,-10.)]; b.poly([(25.,-16.,z+.016),(30.,-16.,z+.016),(30.,-6.,z+.016),(25.,-6.,z+.016)],'PLAIN_5f8a86_.95')
    for i,y in enumerate((-32.,-29.8,-27.6,-25.4)): # running on the spot, with a view of the garden
        with b.at((26.8,y,z),Rz(pi)): b.boxes([(0,0,.11)],[(1.9,.86,.20)],W2,bev=.03); b.boxes([(-.05,0,.215)],[(1.6,.60,.012)],RUB); b.rods([(.86,s*.40,.2) for s in(1,-1)],[(.98,s*.40,1.25) for s in(1,-1)],.03,STEEL,8); b.boxes([(.98,0,1.28)],[(.10,.86,.30)],DK,bev=.03); fx(b,'scr',(.925,0,1.30),pi,'run',.44,.22,i); b.rods([(.90,s*.40,1.05) for s in(1,-1)],[(.40,s*.40,1.02) for s in(1,-1)],.022,DK,8); b.col((0,0,.11),(1.9,.86,.22)); b.col((.98,0,.8),(.14,.9,1.5)); fx(b,'use',(-.2,0,.2),0.,'tread',i) if i==1 else None; i in(0,3) and npc(b,(-.1,0,.22),0.,'jog')
    for i,y in enumerate((-33.,-30.8,-28.6)): # rowing
        with b.at((33.4,y,z)): b.boxes([(0,0,.28)],[(2.3,.14,.10)],STEEL,bev=.02); b.boxes([(-.2,0,.40)],[(.34,.32,.08)],DK,bev=.03); b.lathe([(.30,-.14),(.34,-.10),(.34,.10),(.30,.14),(0,.14)],W2,(28,12)[q],(1.15,0,.48),R=Rx(pi/2)); b.disc((1.15,-.141,.48),.30,W2,24,Rx(pi/2)); b.boxes([(-1.1,0,.13),(.9,0,.13)],[(.06,.6,.26)]*2,STEEL); b.rod((.70,-.22,.74),(.70,.22,.74),.016,WLT,8); b.rod((.72,0,.74),(1.1,0,.62),.006,DK,4); b.boxes([(1.28,0,1.06)],[(.04,.34,.24)],DK,R=[Ry(-.3)]); fx(b,'scr',(1.25,0,1.07),pi,'row',.28,.18,i); b.rod((1.2,0,.7),(1.28,0,.98),.02,STEEL,6); b.col((.1,0,.28),(2.4,.4,.5)); i==1 and fx(b,'use',(-.2,.72,0),-pi/2,'row',i)
    with b.at((38.,-19.,z),Rz(pi)): # iron
        b.boxes([(0,0,.5+.42*i) for i in range(3)],[(.55,4.,.05)],STEEL,R=[Ry(.18)]*3); b.boxes([(0,s*1.95,.75) for s in(1,-1)],[(.5,.07,1.5)],STEEL); b.col((0,0,.75),(.6,4.,1.5))
        for i in range(3):
            for j in range(8 if q==0 else 4): w_=.05+.008*i+.004*j; y=-1.7+j*(.48 if q==0 else 1.1); b.rod((-.16,y,.60+.42*i),(.16,y,.56+.42*i),.014,STL,6); [b.rod((sx*.10-.04 if sx<0 else .06,y,.585+.42*i-sx*.01),(sx*.10+.04 if sx>0 else -.06,y,.585+.42*i-sx*.01),w_+.02,DK,12,cap=True) for sx in(1,-1)]
    with b.at((34.6,-20.4,z)): # the bench with its bar
        b.boxes([(0,0,.44)],[(.32,1.3,.10)],RSE,bev=.03); b.boxes([(0,s*.5,.2) for s in(1,-1)],[(.3,.06,.4)],STEEL); b.rods([(s*.55,.62,0) for s in(1,-1)],[(s*.55,.62,1.16) for s in(1,-1)],.04,STEEL,8); b.rods([(s*.55,.62,1.16) for s in(1,-1)],[(s*.55,.70,1.24) for s in(1,-1)],.018,STEEL,6); fx(b,'bar',(0,.62,1.18),0.); b.col((0,0,.3),(.5,1.4,.6)); b.col((0,.62,.7),(2.2,.2,1.4)); fx(b,'use',(.0,-1.1,0),pi/2,'iron')
    # the wall with holds: five metres up, no ceiling but the ceiling
    b.boxes([(36.,-4.5,z+2.6)],[(7.6,.5,5.1)],'MEGA_b9a98e_.8_0_c'); b.col((36.,-4.5,z+2.6),(7.6,.5,5.1)); r=np.random.default_rng(6)
    for i in range((70,20)[q]): x,zz=32.5+7.*((i*.618)%1),.4+4.5*r.random(); b.lathe([(.07+.05*(i%3),0),(.06+.04*(i%3),.05),(.02,.09),(0,.09)],HU[(i*3)%8],(9,6)[q],(x,-4.76,z+zz),R=Rx(pi/2)@Rz(i*1.3))
    b.boxes([(36.,-6.,z+.16)],[(7.6,2.4,.30)],NVY,bev=.05); b.col((36.,-6.,z+.16),(7.6,2.4,.3)); npc(b,(34.2,-8.,z),pi/2,'look')
    for i,y in enumerate((-14.6,-12.4,-10.2,-8.)): b.boxes([(27.6,y,z+.03)],[(1.9,.66,.02)],[TEA,RSE,GRV,OCH][i],bev=.005)
    C_=['PLAIN_2e3a40_.9','PLAIN_d9843f_.9','PLAIN_c2483a_.9','PLAIN_3f8f9a_.9','PLAIN_e8d9b8_.9']
    wallbars(b,q,(39.86,-10.6,z),pi,4); kettles(b,q,(38.,-23.3,z),pi,8); balls(b,q,(39.4,-27.6,z),pi)
    F_=[('PLAIN_cfd6d4_.9',[(0,0),(1,0),(1,5.2),(0,5.2)])]; [F_.append((C_[(i+1)%5],[(.02+.16*i,0),(.10+.16*i,0),(.42+.16*i,5.2),(.34+.16*i,5.2)])) for i in range(4)]; F_.append(('PLAIN_2e3a40_.9',round_(.80,3.3,.95,15.6))); F_.append(('PLAIN_e8d9b8_.9',round_(.80,3.3,.80,15.6))); painted(b,(39.84,-33.84),(24.2,-33.84),z,F_) # the end wall: four bands that climb, and a sun
    # a lane to push a sledge along, metres painted on it
    b.boxes([(31.2,-19.,z+.022)],[(1.9,14.,.020)],'MEGA_4f8a4a_.95_0_l'); q==0 and [b.boxes([(31.2,-25.6+1.2*i,z+.0335)],[(1.7,.05,.004)],W) for i in range(12)]
    with b.at((31.2,-24.2,z+.03)): b.boxes([(s_*.32,0,.05) for s_ in(1,-1)],[(.08,1.1,.09)],STEEL,bev=.015); b.boxes([(0,0,.12)],[(.7,.5,.05)],STEEL); b.rod((0,0,.14),(0,0,.62),.026,STL,10); [b.rod((0,0,.15+.05*i),(0,0,.195+.05*i),.225,[DK,HU[0],DK,HU[5]][i],(26,10)[q],cap=True) for i in range(4)]; b.rods([(s_*.32,-.42,.1) for s_ in(1,-1)],[(s_*.32,-.46,1.05) for s_ in(1,-1)],.022,STEEL,8); b.col((0,0,.3),(.8,1.1,.7))
    for i,y in enumerate((-19.4,-18.,-16.6)): # wheels that go nowhere
        with b.at((26.2,y,z),Rz(pi)):
            b.boxes([(.5,0,.05),(-.5,0,.05)],[(.08,.56,.07)],DK,bev=.015); b.rod((-.5,0,.09),(.42,0,.16),.035,STEEL,8); b.rod((-.22,0,.13),(-.36,0,.86),.03,STEEL,8); b.rod((.36,0,.16),(.52,0,1.08),.03,STEEL,8); b.boxes([(-.37,0,.90)],[(.27,.17,.06)],DK,bev=.025); b.rod((.50,-.22,1.10),(.50,.22,1.10),.016,DK,8); b.rods([(.50,s_*.22,1.10) for s_ in(1,-1)],[(.68,s_*.22,1.16) for s_ in(1,-1)],.016,DK,8); b.rod((.34,-.05,.36),(.34,.05,.36),.25,[RSE,TEA,OCH][i],(26,10)[q],cap=True); b.rod((-.06,-.09,.32),(-.06,.09,.32),.06,STL,10,cap=True); b.rods([(-.06,-.10,.32),(-.06,.10,.32)],[(.04,-.10,.18),(-.16,.10,.46)],.014,STL,6); b.boxes([(.045,-.15,.175),(-.165,.15,.465)],[(.10,.08,.025)],DK); b.boxes([(.56,0,1.25)],[(.03,.30,.20)],DK,bev=.01,R=[Ry(-.3)]); b.col((0,0,.5),(1.1,.5,1.))
    with b.at((39.5,-17.6,z),Rz(pi)): b.boxes([(0,0,1.)],[(.45,1.3,2.)],ASH,bev=.01); q==0 and [b.boxes([(.06,-.42+.42*j,.30+.42*i+.055*k_)],[(.36,.36,.05)],[LIN,'PLAIN_b9d0cf_.95','PLAIN_d9b98a_.95'][(i+j+k_)%3],bev=.015) for i in range(4) for j in range(3) for k_ in range(3)]; b.col((0,0,1.),(.45,1.3,2.)) # towels
    [pot(b,q,(x,y,z),k,1.,c,s_) for x,y,k,c,s_ in((24.9,-5.1,'palm',4,3),(39.2,-32.9,'bigleaf',0,9))]; bench_(b,q,(37.3,-31.4,z),0.,3.2); [b.boxes([(38.2-1.2*i,-32.2,z+.06)],[(.28,.11,.10)],[RSE,TEA,W][i],bev=.03,R=[Rz(.3*i)]) for i in range(3)] if q==0 else None
    b.lathe([(0,.0),(.17,.03),(.19,.12),(.19,1.0),(.14,1.1),(0,1.12)],'PLAIN_7a3a2f_.6',(20,10)[q],(38.4,-29.6,z+.9)); b.rod((38.4,-29.6,z+2.),(38.4,-29.6,z+5.3),.012,DK,5); b.col((38.4,-29.6,z+1.4),(.36,.36,1.2)); [b.rod((32.2+s*.25,-12.6,z+2.4),(32.2+s*.25,-12.6,z+5.3),.012,OCH,5) for s in(1,-1)]; [ringo(b,(32.2+s*.25,-12.6,z+2.26),.13,.016,WLT,Rx(pi/2),20) for s in(1,-1)]
    b.sheet(A([(24.2,-4.34,z+.3),(24.2,-4.34,z+2.5)],[(31.6,-4.34,z+.3),(31.6,-4.34,z+2.5)]),MIR,None,False,to=(28,-20,2)); lockers(b,q,(28.6,-33.6,z),pi/2,8,4,.5,.5) if False else lockers(b,q,(37.4,-33.6,z),pi/2,9,4,.5,.5); label(b,q,(32.,-33.8,z+3.3),pi/2,'You weigh 98 of 100 here. Two are a present',5.6,.4,DK); plate(b,q,(39.84,-25.2,z+2.2),pi,2.2,1.2,'gravity',0); [bulb(b,(x,y,z+4.)) for x,y in((28,-30),(28,-20),(28,-10),(36,-30),(36,-20),(36,-9))]; [npc(b,(x,y,z),a,r_) for x,y,a,r_ in((36.8,-20.6,0.,'look'),(27.6,-12.4,0.,'yoga'),(27.6,-8.,0.,'yoga'))]; vend(b,q,(24.9 if False else 39.3,-15.,z),pi)
# ---------------------------------------------------------------- first gallery: the flat that is yours
@shop((32,20,8.5),17)
def own_(b,q):
    """key number 201: an entrance, a room with a sky in it, a kitchen, a bath, a half storey with the bed, and the terrace. fx 'own' are the things in it that do something"""
    z=Z[1]; 
    if q==2: return
    top=Z[2]-.45; floor_(b,24.,39.9,9.5,29.9,z,OAK); ceil_(b,q,24.1,39.9,9.5,29.9,top-.01,LIN,0); part(b,q,(39.9,9.4),(24.1,9.4),z,top,[],PLS,PLS,.2)
    b.boxes([(32.,y,top-.14) for y in np.arange(11.4,29.9,2.3)],[(15.7,.16,.24)],OAK)
    # the hall, the bath behind it, the half storey over both
    part(b,q,(28.,9.5),(28.,13.6),z,z+2.6,[(.0,.0001,2.)][:0],PLS,PLS); part(b,q,(28.,13.6),(33.2,13.6),z,z+2.6,[(3.6,4.6,2.15)],PLS,TIG); part(b,q,(33.2,13.6),(33.2,9.5),z,z+2.6,[],PLS,TIG)
    zt=mezz(b,q,28.,39.9,9.5,15.2,z,26.8,15.0,-pi/2,()) if False else z+2.72
    b.boxes([(33.95,12.35,zt-.11)],[(11.9,5.7,.20)],ASH); b.boxes([(33.95,12.35,zt-.225)],[(11.8,5.6,.03)],LIN); b.col((33.95,12.35,zt-.11),(11.9,5.7,.22)); stair(b,q,(32.6,16.05,z+.012),pi,2.70,.95,0,ASH,ASH) if False else None
    # its stair along the front of the half storey: thin steps out of the wall
    n=15; x0=38.9; r_=2.70/n; 
    for i in range(n): X=33.4+.30*i; zz=z+r_*(i+1); b.boxes([(X,15.75,zz-.03)],[(.32,.98,.06)],OAK,bev=.008 if q==0 else 0); q==0 and b.rod((X,16.2,zz-.03),(X,16.2,top-.02),.007,BRZ,5)
    L_=math.hypot(.30*n,2.70); b.col((33.4+.15*n-.2,15.75,z+1.35-.11),(L_+.25,1.,.16),Ry(-math.atan2(2.70,.30*n))); b.col((33.4+.15*n,16.22,z+2.6),(.30*n+.2,.05,5.1)) if False else None; [b.col((33.4+.3*i+.15,16.24,z+r_*i+.7),(.62,.05,1.6)) for i in range(0,n,2)]
    rl(b,q,(28.05,15.1),(37.5,15.1),zt); b.boxes([(38.7,15.75,zt-.11)],[(2.3,1.1,.2)],ASH); b.col((38.7,15.75,zt-.11),(2.3,1.1,.22)); rl(b,q,(37.6,16.25),(39.8,16.25),zt); rl(b,q,(28.05,9.6),(28.05,15.1),zt)
    # up there: bed, lamp, a shelf of things, a window to the lane
    quilt(b,q,(33.,11.7,zt),0.,1.7,1); rugs(b,q,(34.9,11.8,zt),0.,1.5,2.4,3); b.boxes([(31.7,10.8,zt+.26)],[(.5,.5,.5)],WLT,bev=.01); b.col((31.7,10.8,zt+.26),(.5,.5,.5)); lampion(b,q,(31.7,10.8,zt+1.2),1.1,r=.15,on=1); own(b,(34.4,11.9,zt),pi,'sleep'); own(b,(31.7,11.5,zt),-pi/2,'lamp',1); books(b,q,(29.2,9.72,zt),pi/2,1.8,3,1.2,31); frame_(b,q,(36.4,9.52,zt+1.3),pi/2,1.1,.8,12); pot(b,q,(38.9,10.3,zt),'fern',.6,2,5); bulb(b,(33.,12.4,zt+1.9))
    # the bath: green tiles, a tub one can lie in
    floor_(b,28.1,33.1,9.5,13.5,z+.004,'MEGA_dfe3da_.25_0_t'); b.sheet(A([(28.09,13.5,z),(28.09,13.5,z+2.5)],[(28.09,9.52,z),(28.09,9.52,z+2.5)]),TIG,None,False,to=(30,11,z+1)); b.sheet(A([(28.1,9.53,z),(28.1,9.53,z+2.5)],[(33.1,9.53,z),(33.1,9.53,z+2.5)]),TIG,None,False,to=(30,11,z+1))
    with b.at((29.2,10.6,z)): P=ell(.52,.86,(28,12)[q],p=2.8); [wall(b,P*k0,z0,z1,CER,P*k1) for k0,k1,z0,z1 in((.78,1.,0.,.58),)]; ring(b,P*.90,P*1.03,.58,CER); wall(b,(P*.90)[::-1],.14,.58,CER); b.poly(np.column_stack([P*.90,np.full(len(P),.46)]),'PLAIN_9fd0cf_.06'); b.col((0,0,.3),(1.,1.7,.6)); b.rods([(.0,-.98,.0),(.0,-.98,.9)],[(.0,-.98,.9),(.0,-.72,.9)],.016,BRS,8)
    basins(b,q,(31.9,9.72,z),pi/2,1); stalls(b,q,(30.6,9.9,z),pi/2,1) if False else None
    with b.at((30.5,9.95,z),Rz(pi/2)): b.boxes([(-.1,0,.42)],[(.16,.40,.84)],CER,bev=.03); b.lathe([(.11,0),(.15,.10),(.20,.36),(.21,.40),(.15,.40),(.10,.28),(0,.22)],CER,20,(.26,0,0),sharp=False); b.col((.1,0,.3),(.7,.44,.6))
    b.sheet(A([(33.08,12.9,z+1.1),(33.08,12.9,z+2.)],[(33.08,11.9,z+1.1),(33.08,11.9,z+2.)]),MIR,None,False,to=(30,12,z+1)); bulb(b,(30.8,11.6,z+2.2)); lampion(b,q,(30.6,11.9,z+2.2),.3,r=.14,on=0)
    # the entrance: hooks, a bench for boots, the wardrobe
    mat_(b,q,(25.3,12.,z),0.,2); b.boxes([(24.55,10.2,z+1.1)],[(.60,1.3,2.2)],WLT,bev=.02) if False else None
    with b.at((27.55,11.6,z),Rz(pi)): b.boxes([(0,0,1.12)],[(.64,2.6,2.24)],ASH,bev=.015); b.boxes([(.325,y,1.12) for y in(-.98,-.33,.33,.98)],[(.012,.62,2.12)],ASH,bev=.004); q==0 and b.boxes([(.345,y,1.1) for y in(-.72,-.07,.07,.72)],[(.02,.02,.5)],BRS); b.col((0,0,1.12),(.66,2.6,2.24)); own(b,(.95,0,0),pi,'wardrobe')
    with b.at((25.9,9.55,z),Rz(pi/2)): b.rod((.05,-1.,1.72),(.05,1.,1.72),.016,BRS,8); [garm(b,(.10,-.7+i*.36,1.70),0.,(2,0,1,3)[i%4],CLO[(i*3)%10]) for i in range(5)] if q==0 else None; b.boxes([(.22,0,.44)],[(.40,2.,.05)],OAK,bev=.01); b.boxes([(.22,s*.9,.21) for s in(1,-1)],[(.36,.05,.42)],OAK); b.col((.22,0,.23),(.4,2.,.46)); q==0 and b.boxes([(.24,-.6+i*.14,.06) for i in(0,1,4,5,8)],[(.28,.10,.12)],DK,bev=.03)
    # the kitchen and a table by the window to the gallery
    kitch(b,q,(39.5,20.2,z),pi,4.8,'PLAIN_3f6a66_.5',TIL,3); own(b,(38.4,19.2,z),0.,'kettle'); fx(b,'tray',(36.35,20.55,z+.925),pi,'Your kitchen')
    with b.at((36.4,19.9,z)): b.boxes([(0,0,.44)],[(.9,2.4,.84)],'PLAIN_3f6a66_.5',bev=.01); b.boxes([(0,0,.90)],[(1.04,2.7,.05)],OAK,bev=.01); b.col((0,0,.46),(1.,2.6,.92)); [stool(b,q,(-.85,y,.14),OCH) for y in(-.7,.1)] if False else None; q==0 and (b.lathe([(.14,0),(.20,.08),(.195,.085),(0,.03)],CLAY[2],22,(0,.5,.925)),[b.lathe([(.04*math.cos(u),.04*math.sin(u)+.04) for u in np.linspace(-1.5,1.5,6)],['PLAIN_d99a2f_.5','PLAIN_7fa03a_.5'][j%2],12,(.09*math.cos(j*1.3),.5+.09*math.sin(j*1.3),.96),sharp=False) for j in range(5)],b.boxes([(.1,-.5,.945)],[(.32,.5,.03)],WLT,bev=.005))
    [lampion(b,q,(36.4,y,z+2.3),2.2,BRZ,.17,0) for y in(19.1,20.7)]
    table(b,q,(26.,20.6,z),.62,.74,OAK); [chair(b,q,(26.+1.*math.cos(t),20.6+1.*math.sin(t),z),t+pi,OAK,c) for t,c in((.5,TEA),(2.2,OCH),(3.9,TEA),(5.4,OCH))]; lampion(b,q,(26.,20.6,z+2.35),2.2,r=.30,on=0); lampion(b,q,(31.2,25.2,z+3.1),1.9,r=.40,on=0); q==0 and (b.lathe([(.05,0),(.08,.07),(.045,.17),(.055,.20)],CLAY[1],16,(26.,20.6,z+.74)),leafs(b,(26.,20.6,z+.92),.34,3))
    # the big room: sofa to the window, a stove without fire, a desk, the shelf for what one brings home
    rugs(b,q,(31.4,25.2,z),pi/2,3.4,5.2,1); sofa(b,q,(31.4,22.9,z),pi/2,3.2,GRV); sofa(b,q,(28.2,25.8,z),0.,1.1,RSE); table(b,q,(31.2,25.,z),.55,.40,OAK); standlamp(b,q,(33.8,22.8,z)); own(b,(34.4,23.9,z),pi*1.25,'lamp',0); q==0 and (b.boxes([(31.3,25.1,z+.42),(31.0,24.8,z+.415)],[(.24,.32,.03),(.2,.28,.02)],NVY),b.lathe([(.035,0),(.04,.085),(.036,.085)],RSE,14,(31.5,24.8,z+.40)))
    with b.at((24.62,24.9,z)): # the long low shelf under the window to the court: an empty place for finds
        b.boxes([(0,0,.05+.40*i) for i in range(3)],[(.44,4.4,.035)],OAK,bev=.005); b.boxes([(0,y,.45) for y in(-2.18,-.73,.73,2.18)],[(.44,.035,.84)],OAK); b.col((0,0,.44),(.46,4.4,.88)); own(b,(1.0,.0,0),pi,'shelf'); [fx(b,'find',(0,-1.95+i*.43,.87 if i<10 else .47),0.,i) for i in range(10)]
    with b.at((39.3,26.6,z),Rz(pi)): # desk, radio, lamp
        b.boxes([(0,0,.73)],[(.74,2.2,.045)],OAK,bev=.008); b.boxes([(.0,-.85,.36)],[(.68,.42,.70)],ASH,bev=.008); b.boxes([(0,1.05,.36)],[(.7,.05,.72)],OAK); b.col((0,0,.38),(.76,2.2,.76)); own(b,(.95,.55,0),pi,'radio'); own(b,(.95,-.4,0),pi,'letterhome'); chair(b,q,(.72,-.2,0),pi,OAK,TEA)
        if q==0: b.boxes([(-.12,.65,.86)],[(.20,.44,.24)],WDK,bev=.03); b.lathe([(.075,0),(.08,.012),(.0,.02)],BRS,20,(-.02,.56,.87),R=Ry(pi/2)); b.boxes([(-.018,.77,.87)],[(.01,.14,.10)],'EMIT_ffcf7a_1.6'); b.rods([(-.2,-.75,.75),(-.2,-.75,1.15)],[(-.2,-.75,1.15),(.06,-.62,1.28)],.010,BRS,6); b.lathe([(.085,-.06),(.03,.02),(0,.03)],BRS,18,(.08,-.61,1.27)); b.boxes([(.05,-.05,.757)],[(.21,.30,.006)],LIN,R=[Rz(.2)]); b.rod((.02,.16,.762),(.10,.28,.762),.004,DK,6); [b.boxes([(-.24,.05+.05*i,.87)],[(.16,.035,.23)],CLO[i]) for i in range(7)]
    books(b,q,(39.7,23.4,z),pi,1.6,6,2.5,21); wallart(b,q,(39.88,16.9),(39.88,17.9),z,2.4,5,'p',bay=1.) if False else None; [frame_(b,q,(39.86,y,z+h),pi,w,hh,s) for y,h,w,hh,s in((28.8,1.5,.5,.7,2),)]; b.lathe([(.20,0),(.215,.01),(.285,.42),(.30,.43),(.30,.46),(.262,.46),(.255,.40),(0,.40)],CLAY[0],(26,10)[q],(25.2,28.7,z),mats=[CLAY[0]]*6+[SOIL]); b.col((25.2,28.7,z+.25),(.5,.5,.5)); fx(b,'plant',(25.2,28.7,z+.40),0.); pot(b,q,(38.9,29.,z),'palm',.9,1,6); pot(b,q,(24.8,17.6,z),'bigleaf',.8,3,4); own(b,(26.1,28.2,z),pi*.8,'plant'); pot(b,q,(38.2,24.9,z),'cactus',.5,4,2)
    for x0_,x1_ in((25.4,31.4),(35.3,38.7)): b.rod((x0_-.1,29.62,z+4.66),(x1_+.1,29.62,z+4.66),.018,BRZ,8); fx(b,'curt',(x0_,29.62,z+.05),0.,x1_-x0_,4.58)
    own(b,(30.,28.6,z),pi/2,'drapes'); [bulb(b,p) for p in((31.4,25.4,z+3.6),(37.,20.,z+3.2),(26.,20.6,z+2.),(26.,12.,z+3.),(38.,27.,z+2.4))]; own(b,(24.9,13.2,z),pi,'rules')
    # the terrace: two chairs, lanterns, tomatoes
    zt=z; [b.boxes([(x,33.35,zt+.24)],[(2.,.46,.44)],WLT,bev=.01) for x in(27.,37.)]; [b.col((x,33.35,zt+.24),(2.,.46,.44)) for x in(27.,37.)]; q<2 and [clump(b,q,x+dx,33.35,zt+.42,.34,.8) for x in(27.,37.) for dx in(-.6,0.,.6)]; [chair(b,q,(x,32.,zt),a,OAK,OCH) for x,a in((31.,pi/2-.3),(33.2,pi/2+.3))]; table(b,q,(32.1,32.3,zt),.3,.6,OAK); pot(b,q,(24.9,32.9,zt),'agave',.9,1,2); hang(b,q,(24.6,33.5,zt+2.5),(39.4,33.5,zt+2.5),9); [b.rod((x,33.6,zt),(x,33.6,zt+2.55),.02,STEEL,6) for x in(24.6,39.4)]; None
def hang(b,q,p0,p1,n=9,sag=.45,m='EMIT_ffd08a_2.4'): # a string of small lamps
    p0,p1=A(*p0),A(*p1); t=np.linspace(0,1,n*3+1)[:,None]; P=p0+(p1-p0)*t; P[:,2]-=sag*4*(t*(1-t))[:,0]; b.rods(P[:-1],P[1:],.006,DK,4)
    if q<2: [b.lathe([(.028*math.cos(u),.034*math.sin(u)) for u in np.linspace(-1.5,1.5,5)],m,8,(*(P[i]-A(0,0,.05)),),sharp=False) for i in range(1,len(P)-1,3)]
# ---------------------------------------------------------------- somebody's: Anouk and Teo Marsh, and two children
@shop((32,-15,8.5),22)
def marsh(b,q):
    """he welds on the night shift, they play the cello; the children draw on everything that is not theirs as well"""
    z=Z[1]; top=Z[2]-.45
    if q==2: return
    floor_(b,24.,39.9,-33.9,9.3,z,ASH); ceil_(b,q,24.1,39.9,-33.8,9.3,top-.01,LIN); b.boxes([(32.,y,top-.14) for y in np.arange(-32.,9.,2.6)],[(15.7,.14,.22)],ASH); part(b,q,(24.1,-13.8),(39.9,-13.8),z,top,[(6.,7.1,2.2)],'PLAIN_e3c2a4_.85',PLW); part(b,q,(32.6,-33.9),(32.6,-13.8),z,top,[(14.,15.,2.2)],PLW,'PLAIN_cfdcc9_.85'); part(b,q,(32.6,-24.),(39.9,-24.),z,top,[(.6,1.6,2.2)],'PLAIN_cfdcc9_.85','PLAIN_d9d0e0_.85')
    mat_(b,q,(25.4,-6.,z),0.,0); mat_(b,q,(25.4,-7.6,z),0.,3) if False else None; rugs(b,q,(30.6,3.4,z),0.,4.4,5.4,4); sofa(b,q,(27.2,3.6,z),0.,3.4,'PLAIN_b06a4a_.95'); sofa(b,q,(30.6,7.8,z),-pi/2,2.4,'PLAIN_6f8a7c_.95'); table(b,q,(30.2,3.6,z),.6,.38,OAK); standlamp(b,q,(25.2,7.6,z)); books(b,q,(36.4,9.14,z),-pi/2,4.4,7,2.9,13); kitch(b,q,(39.5,-8.6,z),pi,5.,'PLAIN_d9a441_.5',TIL,4); fx(b,'use',(38.4,-9.6,z),0.,'fridge')
    with b.at((34.,-7.6,z)): # a big table with a game on it, homework, jam
        b.boxes([(0,0,.73)],[(1.2,2.6,.05)],OAK,bev=.012); b.boxes([(sx*.5,sy*1.15,.36) for sx in(1,-1) for sy in(1,-1)],[(.08,.08,.72)],OAK); b.col((0,0,.38),(1.2,2.6,.76)); [chair(b,q,(s*.95,y,0),pi if s>0 else 0.,OAK,[TEA,OCH,RSE,GRV][int(y>0)*2+(s>0)]) for s in(1,-1) for y in(-.7,.7)]
        if q==0: b.boxes([(.25,-.7,.762),(.22,-.66,.768),(-.3,.5,.76)],[(.21,.30,.004),(.21,.30,.004),(.42,.42,.01)],LIN,R=[Rz(.2),Rz(-.1),Rz(.1)]); [b.lathe([(.02,0),(.02,.03),(.012,.05),(0,.055)],HU[j%8],8,(-.45+.1*(j%4),.36+.1*(j//4),.765)) for j in range(11)]; b.lathe([(.04,0),(.045,.09),(.04,.10),(.04,.11),(0,.11)],'PLAIN_a5303a_.2',14,(.1,.1,.755)); [b.boxes([(.3+.03*j,-.3+.05*j,.768)],[(.008,.13,.008)],HU[j],R=[Rz(.4*j)]) for j in range(5)]
    lampion(b,q,(34.,-7.6,z+2.2),2.3,r=.34); cello(b,q,(37.6,4.4,z),pi*.9); chair(b,q,(36.6,5.6,z),-pi*.5,OAK,OCH); fx(b,'use',(36.7,4.,z),0.,'cello')
    with b.at((35.8,3.,z)): b.rods([(0,0,.0),(0,0,.0),(0,0,0)],[(.3,0,0.0),(-.15,.26,0.),(-.15,-.26,0.)],.01,DK,5); b.rod((0,0,0),(0,0,1.05),.012,DK,6); b.boxes([(0,0,1.2)],[(.03,.5,.34)],DK,R=[Ry(.25)]); q==0 and b.boxes([(.02,s*.11,1.2) for s in(1,-1)],[(.006,.20,.28)],LIN,R=[Ry(.25)]*2)
    # welder's corner: a helmet, a lizard out of bolts, drawings on the wall as high as a child reaches
    with b.at((25.1,-11.6,z),Rz(0.)): b.boxes([(0,0,.45)],[(.8,2.2,.06)],STEEL); b.boxes([(0,s*1.,.22) for s in(1,-1)],[(.7,.06,.44)],STEEL); b.col((0,0,.24),(.8,2.2,.48)); b.lathe([(.16,0),(.17,.15),(.14,.28),(.06,.34),(0,.35)],DK,18,(.05,-.6,.48)); b.boxes([(.205,-.6,.64)],[(.02,.18,.10)],GLB); q==0 and [b.rod((.1+.035*i,.2+.05*math.sin(i*.9),.55),(.135+.035*i,.2+.05*math.sin((i+1)*.9),.55),.030-.0022*i,STEEL,6) for i in range(11)]
    if q==0:
        r=np.random.default_rng(14)
        for i in range(17): y=-5.4+5.*((i*.618)%1); w_=r.uniform(.2,.32); zz=z+.5+r.uniform(0,.75); b.boxes([(39.88,y-.0,zz)],[(.004,w_,w_*.75)],[LIN,'PLAIN_f3dca0_.9','PLAIN_d3e0f0_.9'][i%3],R=[Rx(r.uniform(-.12,.12))]); b.disc((39.874,y+r.uniform(-.05,.05),zz),.04+.03*r.random(),HU[i%8],10,Ry(-pi/2)); b.boxes([(39.874,y,zz-.06)],[(.002,w_*.7,.012)],HU[(i+3)%8])
    with b.at((27.6,-2.,z)): # a tent out of a blanket and two chairs
        P=np.stack([np.array([(-.9,y,.0) for y in(-.9,-.3,.3,.9)]),np.array([(0.,y,1.15-.10*math.cos(y*3)) for y in(-.9,-.3,.3,.9)]),np.array([(.9,y,0.) for y in(-.9,-.3,.3,.9)])]); b.sheet(P,QLT[2],None,False,fix=1); b.sheet(P,QLT[1],None,False,flip=True,fix=1); b.col((0,0,.4),(1.2,1.8,.8)); q==0 and b.boxes([(0.,.2,.05)],[(.7,1.1,.08)],QLT[0],bev=.03)
    quilt(b,q,(28.,-31.6,z),0.,1.7,2); rugs(b,q,(28.,-28.,z),0.,3.,2.,5); b.boxes([(30.,-32.9,z+.26),(26.,-32.9,z+.26)],[(.5,.5,.5)]*2,WLT,bev=.01); lampion(b,q,(28.,-29.,z+3.),1.8,r=.28); books(b,q,(32.42,-29.,z),pi,2.,5,2.1,17); pot(b,q,(25.,-25.,z),'palm',.9,2,8)
    with b.at((29.,-16.6,z),Rz(0)): b.boxes([(0,-1.,1.1)],[(2.6,.62,2.2)],ASH,bev=.015) if False else None
    bunk(b,q,(38.4,-27.4,z),pi/2); rugs(b,q,(35.6,-28.6,z),.2,2.6,3.,0); toys(b,q,(35.4,-27.6,z),16,2); b.boxes([(36.,-33.5,z+.5)],[(3.,.5,.06)],WLT); b.boxes([(34.6,-33.5,z+.24),(37.4,-33.5,z+.24)],[(.05,.46,.48)]*2,WLT); b.col((36.,-33.5,z+.27),(3.,.5,.54)); lampion(b,q,(36.,-28.5,z+3.),1.8,QLT[1],.26); globe_(b,q,(37.,-33.5,z+.53)); glow(b,q,33.,39.6,-33.6,-24.4,top-.03)
    floor_(b,32.7,39.9,-23.9,-13.9,z+.004,'MEGA_dfe3da_.25_0_t'); basins(b,q,(36.4,-13.98,z),-pi/2,2)
    with b.at((38.9,-20.,z)): P=ell(.52,.9,(28,12)[q],p=2.8); wall(b,P*.78,0,.58,CER,P); ring(b,P*.9,P*1.03,.58,CER); wall(b,(P*.9)[::-1],.14,.58,CER); b.poly(np.column_stack([P*.9,np.full(len(P),.3)]),CER); b.col((0,0,.3),(1.,1.8,.6)); q==0 and b.lathe([(.05,.0),(.06,.05),(.03,.09),(.035,.12),(0,.14)],'PLAIN_f0c23a_.5',12,(.1,.5,.31))
    [b.boxes([(33.2,y,z+.9)],[(.66,.64,.86)],W2,bev=.03) for y in(-21.,-20.2)][:0]; [bulb(b,p) for p in((30.,3.6,z+3.6),(34.,-7.6,z+1.9),(28.,-28.,z+2.6),(36.,-28.,z+2.6),(36.,-19.,z+3.),(28.,-18.,z+3.))]; npc(b,(34.9,-3.8,z),pi*.8,'host:anouk'); npc(b,(37.9,-7.2,z),0.,'host:teo'); sofa(b,q,(25.3,-18.,z),0.,2.4,TEA); books(b,q,(28.4,-14.,z),-pi/2,2.4,6,2.5,19); frame_(b,q,(24.14,-27.6,z+1.9),0.,1.3,1.,21)
    # a low wall of shelves, seen through, between the sofa and the table: birds out of spoons, records, a wireless, half a clock
    with b.at((31.2,-1.6,z)):
        b.boxes([(0,0,.04+.44*i) for i in range(4)],[(4.6,.36,.04)],OAK,bev=.006); b.boxes([(-2.28+.912*i,0,.70) for i in range(6)],[(.035,.34,1.32)],OAK); b.col((0,0,.70),(4.6,.36,1.40))
        if q<2:
            r=np.random.default_rng(23)
            for i in range(5):
                for j in range(3):
                    x0_,z_=-2.25+.912*i,.065+.44*j; k=int(r.integers(5)) if q==0 else 0
                    if k<2: xx=x0_+.03; n_=0; 
                    while k<2 and xx<x0_+.80: w_=r.uniform(.02,.05); h_=r.uniform(.22,.34); b.boxes([(xx+w_/2,0,z_+h_/2)],[(w_*.9,.22,h_)],(CLO+HU)[int(r.integers(18))]); xx+=w_
                    if k==2: b.boxes([(x0_+.43,0,z_+.13)],[(.66,.30,.26)],'PLAIN_a98552_.9',bev=.03)
                    if k==3: [b.lathe([(.05,0),(.07+.01*c,.07),(.04,.13),(.04,.17)],CLAY[(c+i)%5],12,(x0_+.18+.24*c,0,z_)) for c in range(3)]
                    if k==4: b.boxes([(x0_+.40,0,z_+.14)],[(.46,.20,.26)],WDK,bev=.03); b.disc((x0_+.30,-.103,z_+.15),.07,BLK,14,Rx(pi/2)); b.disc((x0_+.30,.103,z_+.15),.07,BLK,14,Rx(-pi/2))
            for i in range(5): # birds made of spoons and nuts
                x_,y_=-1.9+.95*i,.02*(i%2); s_=1. if i%2 else -1.; b.lathe([(0,-.10),(.045,-.04),(.05,.02),(.02,.10),(0,.12)],STEEL,10,(x_,y_,1.56),R=Ry(s_*pi/2),sharp=False); b.lathe([(.026*math.cos(u),.026*math.sin(u)) for u in(-1.4,-.5,.5,1.4)],STL,10,(x_+s_*.13,y_,1.60),sharp=False); b.rod((x_+s_*.15,y_,1.60),(x_+s_*.20,y_,1.595),.007,OCH,5,r2=.002); b.rods([(x_,y_+.015*k_,1.53) for k_ in(1,-1)],[(x_+.01,y_+.02*k_,1.42) for k_ in(1,-1)],.004,STL,4); [b.boxes([(x_-s_*(.06+.03*j),y_+.05*k_,1.575+.02*j)],[(.13,.012,.035)],STL,R=[Rz(s_*k_*.35)@Ry(s_*.2)]) for j in range(2) for k_ in(1,-1)]
    # a bird as tall as a door, not finished: he works at it on free afternoons
    with b.at((29.4,-11.4,z),Rz(.5)):
        b.lathe([(.55,0),(.55,.05),(0,.05)],STEEL,(26,10)[q]); b.col((0,0,.9),(.7,.7,1.8)); b.rods([(.1,s_*.10,.05) for s_ in(1,-1)],[(-.06,s_*.10,.62) for s_ in(1,-1)],.016,STEEL,7); b.rods([(-.06,s_*.10,.62) for s_ in(1,-1)],[(.05,s_*.10,1.10) for s_ in(1,-1)],.018,STEEL,7)
        if q==0:
            g=np.random.default_rng(12); t=np.linspace(0,1,15); N_=np.column_stack([.30+.10*np.sin(t*5.2)+.10*t,0*t,1.36+.72*t]); b.rods(N_[:-1],N_[1:],.030,STEEL,7)
            for i in range(120): u_=i*2.39996; h_=i/119; r_=.21*math.sin(.35+2.5*h_); c=A(-.34+.72*h_,r_*math.cos(u_),1.16+.10*h_+r_*.86*math.sin(u_)); n_=A(.0,math.cos(u_),math.sin(u_)); i%9!=4 and b.boxes([c],[(.13,.055,.008)],[STL,STEEL,'PLAIN_9a6a3a_.35_.6','PLAIN_5a7f86_.4_.5'][int(g.integers(4))],R=[Rx(u_-pi/2)@Ry(-.16)])
            b.lathe([(.07*math.cos(u),.055*math.sin(u)) for u in np.linspace(-1.5,1.5,8)],STL,14,tuple(N_[-1]),sharp=False); b.rod(tuple(N_[-1]+A(.05,0,0)),tuple(N_[-1]+A(.34,0,-.03)),.018,OCH,7,r2=.003); [b.rod(tuple(N_[-1]+A(-.05,.01*k_,.03)),tuple(N_[-1]+A(-.26-.04*k_,.02*k_,.10-.05*k_)),.004,DK,4) for k_ in(0,1,2)]; [b.boxes([(-.52-.06*i,.03*(i-1.5),1.10-.03*i)],[(.34,.05,.008)],[STL,STEEL][i%2],R=[Ry(.35)@Rz(.1*(i-1.5))]) for i in range(4)]
    b.boxes([(29.4,-11.4,z+.016)],[(2.6,2.4,.010)],'PLAIN_8b8f8d_.9'); q==0 and [b.boxes([(28.3+.19*i,-10.6-.14*((i*5)%7),z+.028)],[(.10,.05,.008)],[STL,'PLAIN_9a6a3a_.35_.6'][i%2],R=[Rz(i*1.3)]) for i in range(9)]; track(b,q,(28.,-11.4),(31.,-11.4),top-.35,3)
    # an easel with yesterday's sheet, paints, a rope to climb, a line of washing the children made
    with b.at((37.9,-.9,z),Rz(2.6)): b.rods([(0,s_*.34,0) for s_ in(1,-1)]+[(-.5,0,0)],[(-.12,s_*.06,1.5) for s_ in(1,-1)]+[(-.14,0,1.5)],.016,OAK,6); b.boxes([(-.045,0,.92)],[(.02,.76,.60)],OAK,R=[Ry(-.08)]); b.boxes([(-.030,0,.94)],[(.006,.66,.50)],LIN,R=[Ry(-.08)]); b.col((-.1,0,.7),(.5,.7,1.4)); q==0 and [b.disc((-.024-.004*j,-.16+.15*j,.90+.07*(j%2)),.075-.01*j,HU[(j*3+1)%8],14,Ry(pi/2-.08)) for j in range(3)]
    b.rod((27.,-5.6,z+.5),(27.,-5.6,top),.022,'PLAIN_cbb894_.95',8); b.lathe([(.05,-.05),(.07,0),(.05,.05)],'PLAIN_cbb894_.95',10,(27.,-5.6,z+.5),sharp=False); bunting(b,q,(24.3,-6.2,top-.2),(39.8,-6.8,top-.2),26,.5,3)
    [figure_(b,q,(39.84,y_,z+2.5),k_,.9,1.1) for y_,k_ in((.2,11),(1.5,20))]; rugs(b,q,(28.6,-18.2,z),0.,4.2,3.2,2); standlamp(b,q,(25.,-16.2,z)); wallart(b,q,(32.50,-14.1),(32.50,-23.6),z+.1,top-z-.5,17,'bpb',bay=2.4)
    with b.at((39.7,8.4,z),Rz(pi)): b.boxes([(0,0,1.7)],[(.05,1.4,.14)],OAK,bev=.01); q==0 and [garm(b,(.14,-.5+.25*i,1.68),0.,(0,1,3,0,1)[i],CLO[(i*3+1)%10]) for i in range(5)]; b.boxes([(.18,0,.22)],[(.34,1.4,.05)],OAK); q==0 and [b.boxes([(.18,-.55+.19*i,.30)],[(.26,.085,.10)],[RSE,DK,TEA,WDK,OCH,W][i],bev=.025) for i in range(6)]
    [frame_(b,q,(32.,9.2,z+1.9),-pi/2,1.1,.8,23)]
def cello(b,q,p,a): # a cello on its stand
    with b.at(p,Rz(a)@Ry(-.16)):
        y=np.array([0,.14,.20,.215,.19,.15,.135,.145,.165,.175,.15,.08,0]); zz=np.array([0,.01,.06,.16,.27,.34,.39,.45,.52,.60,.69,.745,.75]); P=np.vstack([np.column_stack([y,zz]),np.column_stack([-y[1:-1][::-1],zz[1:-1][::-1]])]); M='PLAIN_7d3a1a_.22'
        b.prism(P,-.06,.06,M,top=M) if False else None; n=len(P); F=np.column_stack([np.full(n,.065),P]); K=np.column_stack([np.full(n,-.065),P]); b.poly(F,M); b.poly(K,M,True); b.sheet(np.stack([np.vstack([K,K[:1]]),np.vstack([F,F[:1]])],1),'PLAIN_5f2a12_.25',None,False); b.col((0,0,.6),(.3,.44,1.2))
        b.boxes([(.02,0,1.02)],[(.03,.035,.62)],WDK); b.boxes([(.075,0,.80)],[(.02,.05,.72)],BLK); b.lathe([(.03,0),(.035,.03),(.0,.05)],WDK,12,(.03,0,1.34)); b.rods([(.03,s*.055,1.24+.05*i) for s in(1,-1) for i in(0,1)],[(.03,0,1.24+.05*i) for s in(1,-1) for i in(0,1)],.007,BLK,6); b.boxes([(.095,0,.30)],[(.06,.10,.008)],WLT); q==0 and b.rods([(.088,(i-1.5)*.011,.10) for i in range(4)],[(.088,(i-1.5)*.006,1.18) for i in range(4)],.0012,STL,3); b.rod((0,0,0),(0,0,-.16),.008,STL,6); b.boxes([(.07,s*.085,.33) for s in(1,-1)],[(.003,.008,.13)],BLK)
def bunk(b,q,p,a): # two beds over each other, a ladder, a curtain
    with b.at(p,Rz(a)):
        b.boxes([(sx*1.,sy*.46,.95) for sx in(1,-1) for sy in(1,-1)],[(.08,.08,1.9)],OAK); b.boxes([(0,0,.30),(0,0,1.32)],[(2.,.92,.10)]*2,OAK); b.boxes([(0,0,.42),(0,0,1.44)],[(1.94,.86,.14)]*2,WHB,bev=.04); b.boxes([(.18,0,.51),(.18,0,1.53)],[(1.5,.90,.06)]*2,[QLT[1]][0],bev=.02); b.boxes([(.18,-.3+.2*i,.543+1.02*j) for i in range(4) for j in(0,1)],[(1.5,.07,.006)],QLT[2]); b.boxes([(-.78,0,.54),(-.78,0,1.56)],[(.32,.56,.12)]*2,WHB,bev=.05); b.boxes([(0,.47,1.66),(0,-.47,1.66)],[(2.,.03,.16)]*2,OAK); b.rods([(.72+.30*i,.56,.0) for i in(0,1)],[(.72+.30*i,.50,1.75) for i in(0,1)],.022,OAK,6); b.rods([(.72,.555-.01*i,.3+.28*i) for i in range(5)],[(1.02,.555-.01*i,.3+.28*i) for i in range(5)],.016,OAK,6); b.col((0,0,.9),(2.1,1.,1.8))
def toys(b,q,p,n=14,r=1.6,seed=4): # blocks, a ball, a ship, a beast on wheels
    if q: return
    g=np.random.default_rng(seed)
    for i in range(n): t=i*2.399; R_=r*math.sqrt((i+.5)/n); s=g.uniform(.05,.09); b.boxes([(p[0]+R_*math.cos(t),p[1]+R_*math.sin(t),p[2]+s/2+.005)],[(s,s,s)],HU[i%8],bev=.006,R=[Rz(g.uniform(0,3))])
    b.lathe([(.11*math.cos(u),.11*math.sin(u)+.11) for u in np.linspace(-1.5,1.5,9)],HU[5],18,(p[0]+.3,p[1]-.5,p[2]),sharp=False); [b.boxes([(p[0]-.5,p[1]+.4,p[2]+.05+.07*i)],[(.09-.012*i,.09-.012*i,.068)],HU[i],bev=.005,R=[Rz(.2*i)]) for i in range(6)]
def globe_(b,q,p,r=.16): x,y,z=p; b.lathe([(r*math.cos(u),r*math.sin(u)) for u in np.linspace(-1.5,1.5,(13,6)[q])],'PLAIN_2f6f9a_.4',(24,10)[q],(x,y,z+r+.10),sharp=False); b.lathe([(.09,0),(.09,.015),(.015,.03),(.015,.1)],BRS,16,p); [b.lathe([(r*1.01*math.cos(u),r*1.01*math.sin(u)) for u in(u0,u0+.25,u0+.5)],'PLAIN_6a8a4a_.8',8,(x,y,z+r+.10),sharp=False,a0=a0,a1=a0+1.1) for u0,a0 in((-.3,0.),(.2,2.2),(-.7,4.))] if q==0 else None
def glow(b,q,x0,x1,y0,y1,z): # paper stars on a ceiling
    if q: return
    g=np.random.default_rng(3)
    for i in range(46): x,y=g.uniform(x0,x1),g.uniform(y0,y1); s=g.uniform(.03,.07); t=g.uniform(0,3); P=np.array([((s if k%2==0 else s*.42)*math.cos(t+k*pi/5),(s if k%2==0 else s*.42)*math.sin(t+k*pi/5)) for k in range(10)]); b.poly(np.column_stack([P+A(x,y),np.full(10,z)]),'EMIT_d9f0b0_.9',True)
# ---------------------------------------------------------------- somebody's: Ilse Brandt, eighty-one, who hung the ribs
@shop((-32,20,8.5),17)
def ilse(b,q):
    """thirty-one years outside on ropes; now plants, birds of paper, and every ship she ever painted, small"""
    z=Z[1]; top=Z[2]-.45
    if q==2: return
    floor_(b,-39.9,-24.,9.5,29.9,z,'MEGA_8a5f3c_.45_0_o'); ceil_(b,q,-39.9,-24.1,9.5,29.9,top-.01,LIN); part(b,q,(-24.1,9.4),(-39.9,9.4),z,top,[],'PLAIN_6f8f86_.9',PLS,.2); part(b,q,(-39.9,15.4),(-32.4,15.4),z,top,[(5.9,6.9,2.2)],'PLAIN_d8cba8_.85','PLAIN_6f8f86_.9')
    b.boxes([(-32.,y,top-.14) for y in np.arange(11.4,29.9,2.3)],[(15.7,.16,.24)],WDK); mat_(b,q,(-25.3,12.,z),pi,3); rugs(b,q,(-29.,13.,z),pi/2,1.6,4.,3); rugs(b,q,(-31.4,22.,z),0.,4.6,6.,0)
    sofa(b,q,(-35.2,22.,z),0.,2.4,'PLAIN_7a4a46_.95'); sofa(b,q,(-29.8,19.4,z),pi*.75,1.2,'PLAIN_5a6f4a_.95'); table(b,q,(-32.6,22.,z),.6,.44,WDK); standlamp(b,q,(-35.6,23.9,z)); q==0 and (b.lathe([(.07,0),(.10,.05),(.10,.10),(.06,.15),(.065,.17),(0,.19)],CLAY[2],20,(-32.5,22.1,z+.44)),[b.lathe([(.05,0),(.075,.006),(.07,.01),(0,.006)],CER,16,(-32.6+dx,21.8+dy,z+.44)) for dx,dy in((.25,.0),(-.2,.1))],[b.lathe([(.024,0),(.036,.05),(.033,.05)],CER,14,(-32.6+dx,21.8+dy,z+.447)) for dx,dy in((.25,.0),(-.2,.1))])
    # ships on shelves, all round: each one she painted
    for k,(p,a,L) in enumerate((((-39.7,20.4,z),0.,5.),((-39.7,26.2,z),0.,4.8))):
        with b.at(p,Rz(a)):
            b.boxes([(.0,0,.9+.62*i) for i in range(4)],[(.42,L,.035)],WDK,bev=.006); b.boxes([(-.18,0,1.85)],[(.03,L,2.)],'PLAIN_54706a_.9'); b.boxes([(0,0,.42)],[(.44,L,.80)],WDK,bev=.01); b.col((0,0,1.5),(.44,L,3.)); [fx(b,'use',(.9,-L/4+i*L/2,0),pi,'ships',k*2+i) for i in(0,1)]
            if q==0:
                for i in range(4):
                    for j in range(5): ship_(b,(0,-L/2+.5+j*(L-1.)/4,.93+.62*i),k*20+i*5+j); b.boxes([(.213,-L/2+.5+j*(L-1.)/4,.905+.62*i)],[(.004,.16,.026)],BRS)
                b.boxes([(.02,0,.885+.62*i) for i in range(1,4)],[(.02,L-.1,.012)],WRM)
    birds(b,(-31.6,22.6,z+2.9,z+5.2),3.4,34,8); jungle=[(-25.,28.8,'palm',1.2),(-27.,29.,'fern',1.),(-29.4,28.9,'bigleaf',1.),(-33.,28.8,'banana',1.),(-35.2,29.,'agave',.9),(-24.9,24.6,'fig',1.),(-25.,20.6,'fern',.9),(-24.9,17.,'bigleaf',.9),(-38.8,29.,'palm',1.)]; [pot(b,q,(x,y,z),k,s,i,i*3) for i,(x,y,k,s) in enumerate(jungle)]; greens(b,q,(-24.5,22.6,z),pi,2.6,1.7,5)
    # the work table: a ship half done under a lens
    with b.at((-29.4,26.4,z),Rz(pi/2)):
        b.boxes([(0,0,.73)],[(.9,2.2,.05)],WDK,bev=.01); b.boxes([(sx*.38,sy*1.,.36) for sx in(1,-1) for sy in(1,-1)],[(.07,.07,.72)],WDK); b.col((0,0,.38),(.9,2.2,.76)); chair(b,q,(-.75,0,0),0.,WDK,RSE); fx(b,'use',(-.8,.9,0),0.,'model')
        if q==0: ship_(b,(.05,0,.80),77,1.5); ringo(b,(-.12,.34,1.12),.085,.008,BRS,Rx(pi/2)@Ry(.5)); b.rods([(-.1,.60,.76),(-.1,.60,1.0)],[(-.1,.60,1.0),(-.12,.42,1.10)],.007,BRS,6); [b.lathe([(.022,0),(.024,.04),(.014,.05),(.014,.06),(0,.06)],HU[i],12,(.3,-.8+i*.07,.757)) for i in range(8)]; b.rods([(-.2+.03*i,-.55,.765) for i in range(4)],[(-.16+.03*i,-.38,.765) for i in range(4)],.003,[WLT,STL,WLT,BRS][0],5); b.rods([(.3,.9,.75),(.3,.9,1.2)],[(.3,.9,1.2),(.02,.5,1.42)],.012,DK,6); b.lathe([(.09,-.07),(.03,.03),(0,.03)],DK,18,(.0,.47,1.40)); b.disc((0.,.47,1.335),.07,WRM,16,Rx(pi))
    # kitchen in a corner, bed behind the wall, the rope
    kitch(b,q,(-36.6,15.75,z),pi/2,4.4,'PLAIN_8fa39a_.5',TIO,2); table(b,q,(-29.4,16.4,z),.5,.74,WDK); [chair(b,q,(-29.4+.9*c_,16.4,z),0. if c_<0 else pi,WDK,OCH) for c_ in(1,-1)]
    quilt(b,q,(-37.6,12.4,z),-pi/2,1.4,4) if False else quilt(b,q,(-37.6,12.5,z),0. if False else pi/2,1.3,4); b.boxes([(-36.,10.0,z+.26)],[(.5,.5,.5)],WDK,bev=.01); frame_(b,q,(-36.4,9.53,z+2.),pi/2,1.5,1.,31); lampion(b,q,(-36.,12.,z+2.6),2.,r=.2)
    with b.at((-29.6,9.66,z+2.4),Rz(pi/2)): # her rope, her belt and helmet, in a place of honour
        b.boxes([(-.04,0,0)],[(.04,2.6,1.3)],'PLAIN_2e4642_.9',bev=.01); q==0 and [ringo(b,(.03+.012*i,-.55,.0),.30-.012*i,.016,'PLAIN_d8753a_.8',Ry(pi/2),30) for i in range(7)]; b.lathe([(.14*math.cos(u),.14*math.sin(u)) for u in np.linspace(0,1.5,6)],'PLAIN_e0b030_.4',20,(.10,.45,.08),sharp=False); b.boxes([(.02,.45,.04)],[(.05,.7,.07)],'PLAIN_6b4a30_.7',bev=.01); q==0 and [ringo(b,(.05,.2+.16*i,-.28),.05,.007,STL,Ry(pi/2),16) for i in range(4)]; fx(b,'use',(.9,0,-2.4),pi,'rope')
    npc(b,(-28.3,25.6,z),pi/2,'host:ilse'); [lampion(b,q,(x,y,z+2.9),2.,r=.26) for x,y in((-32.6,22.),(-29.4,16.4))]; hang(b,q,(-24.3,29.5,z+4.2),(-39.6,29.5,z+4.2),14); [bulb(b,p) for p in((-32.4,22.,z+3.),(-28.6,26.8,z+2.4),(-28.,12.6,z+3.),(-37.,12.,z+2.6),(-36.,18.,z+3.))]
    [pot(b,q,(x,33.,z),k,.9,i,i+4) for i,(x,k) in enumerate(((-38.9,'agave'),(-35.,'bigleaf'),(-29.,'fern'),(-25.,'reed')))]; [chair(b,q,(x,32.2,z),pi/2,WDK,RSE) for x in(-32.6,-31.4)]; hang(b,q,(-39.4,33.5,z+2.5),(-24.6,33.5,z+2.5),9); [b.rod((x,33.6,z),(x,33.6,z+2.55),.02,STEEL,6) for x in(-39.4,-24.6)]
def ship_(b,p,seed=0,k=1.): # a model ship: hull, ring or wings, engines, on a pin
    g=np.random.default_rng(seed+900); x,y,z=p; L=g.uniform(.30,.44)*k; c=[W,HU[seed%8],CLO[seed%10],STL][seed%4]; c2=[HU[(seed+3)%8],STL,BRS][seed%3]; zc=z+.20*k; b.rod((x,y,z),(x,y,zc),.004,BRS,6); b.lathe([(.05*k,0),(.05*k,.012),(.01,.016)],WDK,14,(x,y,z)); R=Rx(-pi/2)
    w=g.uniform(.035,.06)*k; prof=[(.0,-L/2),(w*.7,-L/2),(w*.8,-L*.3),(w,-L*.1),(w*g.uniform(.6,1.),L*.2),(w*.45,L*.4),(0,L/2)]; b.lathe(prof,c,14,(x,y,zc),R=R,sharp=False); t=seed%5
    if t==0: ringo(b,(x,y,zc),.11*k,.014*k,c2,Rx(pi/2),26); b.rods([(x,y,zc)]*4,[(x+.11*k*math.cos(i*pi/2),y,zc+.11*k*math.sin(i*pi/2)) for i in range(4)],.005,STL,5)
    elif t==1: b.boxes([(x+s*.08*k,y-L*.1,zc) for s in(1,-1)],[(.13*k,L*.34,.006)],c2); b.boxes([(x,y-L*.34,zc+.05*k)],[(.006,L*.2,.09*k)],c2)
    elif t==2: [b.lathe([(0,-L*.25),(w*.5,-L*.22),(w*.5,L*.12),(0,L*.2)],c2,10,(x+w*1.3*math.cos(a_),y-L*.14,zc+w*1.3*math.sin(a_)),R=R,sharp=False) for a_ in(0,pi/2,pi,-pi/2)]
    elif t==3: [b.lathe([(r_*math.cos(u),r_*math.sin(u)) for u in np.linspace(-1.5,1.5,8)],[c2,W][i%2],14,(x,y+L*(-.3+.3*i),zc),sharp=False) for i,r_ in enumerate((.055*k,.07*k,.05*k))]
    else: b.boxes([(x+s*.16*k,y,zc) for s in(1,-1)],[(.24*k,L*.3,.005)],'PLAIN_22324e_.25_.4'); b.rod((x-.28*k,y,zc),(x+.28*k,y,zc),.004,STL,5)
    b.lathe([(w*.55,-.02),(w*.35,.0),(0,.0)],DK,12,(x,y-L/2,zc),R=R); b.lathe([(w*.84,-.006),(w*.86,0),(w*.84,.006)],c2,14,(x,y-L*.25,zc),R=R)
# ---------------------------------------------------------------- the first gallery of the other side: children
@shop((-32,-7,8.5),16)
def puddle(b,q):
    """The Puddle: a room that is forty centimetres deep"""
    z=Z[1]; top=Z[2]-.45; y0,y1=-18.,9.3
    if q==2: return
    floor_(b,-39.9,-24.,y0,y1,z,'PLAIN_d8c9a4_.9'); ceil_(b,q,-39.9,-24.1,y0,y1,top-.01,'PLAIN_cfe3e6_.9'); part(b,q,(-24.1,y0),(-39.9,y0),z,top,[],'PLAIN_8fc0c4_.9',PLS)
    t=np.linspace(0,2*pi,(61,21)[q])[:-1]; R_=3.1+.55*np.sin(3*t+.4)+.35*np.sin(5*t); P=np.column_stack([-33.6+R_*np.cos(t),-3.4+R_*1.25*np.sin(t)]) # the puddle: a soft blue sea of balls in a rim one can sit on
    wall(b,P,z,z+.42,'PLAIN_3f8f9a_.9',off(P,.06)); Q=off(P,.38) if area(P)>0 else off(P,-.38); ring(b,Q,off(P,.06),z+.42,'PLAIN_4fa5b0_.9'); wall(b,Q[::-1],z,z+.42,'PLAIN_3f8f9a_.9'); b.poly(np.column_stack([Q,np.full(len(Q),z+.10)]),'PLAIN_2f6f8a_.8'); [b.col((*(P[i]*.95+A(-33.6,-3.4)*.05),z+.2),(.66,.5,.42),Rz(t[i]+pi/2)) for i in range(0,len(P),max(1,len(P)//30))]
    if q==0:
        g=np.random.default_rng(5); K=[HU[5],HU[4],'PLAIN_9fd6dc_.4','PLAIN_f1f1ec_.4',HU[2]]
        for i in range(620): a=i*2.399; r=math.sqrt((i+.5)/620); k=int((a%(2*pi))/(2*pi)*len(P)); p=A(-33.6,-3.4)+(P[k]-A(-33.6,-3.4))*r*.86; rr_=.055+.02*(i%3); b.lathe([(rr_*math.cos(u),rr_*math.sin(u)) for u in(-.9,-.3,.35,.95)]+[(0,rr_)],K[int(g.integers(5))],8,(*p,z+.20+.09*g.random()),sharp=False)
    fx(b,'use',(-29.2,-3.4,z),pi,'puddle')
    # the whale one can go through: ribs, a tail, an eye
    with b.at((-31.4,5.2,z),Rz(0.)):
        u=np.linspace(0,1,(17,7)[q]); v=np.linspace(-.15,pi+.15,(17,9)[q]); rr_=1.35*np.sin(np.clip(u*1.06+.14,0,1)*pi)**.55*(1-.25*u); X=-3.2+6.*u; S_=np.stack([np.stack([X[i]+0*v,rr_[i]*np.cos(v),np.maximum(rr_[i]*1.06*np.sin(v),0.)],-1) for i in range(len(u))]); b.sheet(S_,'PLAIN_3f6f96_.85',None,True,away=(0,0,.4)); b.sheet(S_,'PLAIN_cfe0e6_.9',None,True,to=(0,0,.4)); [b.col((0,s*1.25,.7),(4.6,.25,1.5)) for s in(1,-1)]; b.col((0,0,1.75),(4.6,2.4,.3))
        T_=A((2.5,0,.7),(3.3,.25,1.3),(4.1,1.2,1.7),(3.7,.0,1.45),(4.1,-1.2,1.7),(3.3,-.25,1.3)); b.add(T_,[[0,1,3],[1,2,3],[0,3,5],[3,4,5]],np.zeros((6,2)),'PLAIN_3f6f96_.85'); b.add(T_,[[3,1,0],[3,2,1],[5,3,0],[5,4,3]],np.zeros((6,2)),'PLAIN_3f6f96_.85'); [b.lathe([(.11*math.cos(w_),.11*math.sin(w_)) for w_ in np.linspace(-1.5,1.5,6)],BLK,14,(-2.1,s*1.17,.85),sharp=False) for s in(1,-1)]
    # a drawing floor, low tables, coats for very small people, a shelf of animals
    for i,(x,y) in enumerate(((-27.2,-12.6),(-30.4,-14.4),(-27.,-15.6))): table(b,q,(x,y,z),.6,.48,OAK); [(b.boxes([(x+.85*math.cos(a_),y+.85*math.sin(a_),z+.28)],[(.30,.30,.04)],HU[(i*3+j)%8],bev=.01),b.rods([(x+.85*math.cos(a_)+dx,y+.85*math.sin(a_)+dy,z+.26) for dx in(-.11,.11) for dy in(-.11,.11)],[(x+.85*math.cos(a_)+dx*1.2,y+.85*math.sin(a_)+dy*1.2,z) for dx in(-.11,.11) for dy in(-.11,.11)],.014,OAK,5)) for j,a_ in enumerate((.3,1.9,3.5,5.))]; q==0 and [b.boxes([(x+.25*math.cos(j*2.1),y+.25*math.sin(j*2.1),z+.484)],[(.2,.28,.003)],[LIN,'PLAIN_f3dca0_.9','PLAIN_d3e0f0_.9'][j],R=[Rz(j*1.1)]) for j in range(3)]
    toys(b,q,(-36.8,-13.4,z),38,2.2,7); books(b,q,(-39.6,-13.,z),0.,4.,3,1.2,41); rugs(b,q,(-36.6,-13.4,z),0.,4.4,5.,2)
    with b.at((-24.35,-1.,z),Rz(pi)): b.boxes([(.02,0,1.05)],[(.04,3.,.12)],OAK); q==0 and [(b.rod((.05,-1.35+i*.27,1.05),(.12,-1.35+i*.27,1.08),.012,HU[i%8],6),garm(b,(.14,-1.35+i*.27,1.02),0.,(2,0)[i%2],HU[(i*3)%8],.5) if i%3 else None) for i in range(11)]
    if q==0: # a sky of clouds and one yellow sun on strings; mountains painted on the wall
        for i in range(11):
            x,y=-38.4+((i*.618)%1)*13.,y0+1.5+((i*.382+.2)%1)*(y1-y0-3.); zz=z+3.5+.6*math.sin(i*2.1); b.rod((x,y,zz),(x,y,top),.003,DK,3); [b.lathe([(r_*math.cos(u),r_*.7*math.sin(u)) for u in np.linspace(-1.5,1.5,6)],'PLAIN_f7f7f2_.95',12,(x+dx,y,zz+dz),sharp=False) for dx,dz,r_ in((0,0,.34),(.32,-.06,.24),(-.30,-.07,.26),(.08,.16,.22))]
        x,y=-27.4,3.4; b.rod((x,y,z+3.9),(x,y,top),.004,DK,3); b.lathe([(.42*math.cos(u),.42*math.sin(u)) for u in np.linspace(-1.5,1.5,9)],'EMIT_ffd86a_1.6',24,(x,y,z+3.7),sharp=False)
        for k,(c,h0,s) in enumerate((('PLAIN_7fb0a8_.95',2.1,0.),('PLAIN_5f9a86_.95',1.5,2.),('PLAIN_4a7f5e_.95',.9,4.))): u=np.linspace(-39.85,-24.15,60); H=h0+.55*np.sin(u*.9+s)+.25*np.sin(u*2.3+s*2); b.sheet(np.stack([np.column_stack([u,np.full(60,y0+.10+.008*k),np.full(60,z+.1)]),np.column_stack([u,np.full(60,y0+.10+.008*k),z+.1+H])],1),c,None,True,to=(-32,0,z+1.))
    label(b,q,(-32.,y0+.14,z+4.3),pi/2,'The Puddle. Shoes off, worries too',4.6,.42,OAK); npc(b,(-29.,-11.4,z),pi*1.3,'teacher'); [npc(b,(x,y,z),a,'child') for x,y,a in((-35.6,-12.2,.4),(-37.4,-14.2,2.),(-30.8,-13.1,-pi/2),(-28.6,-7.,pi),(-28.4,1.,2.4))]; [bulb(b,(x,y,z+4.)) for x,y in((-28,-14),(-36,-13),(-34,-4),(-27,-3),(-32,5))]
# ---------------------------------------------------------------- washing, drying, folding, waiting
@shop((-32,-26,8.5),15)
def laundry(b,q):
    z=Z[1]; top=Z[2]-.45; y0,y1=-33.9,-18.2
    if q==2: return
    floor_(b,-39.9,-24.,y0,y1,z,'MEGA_cfd6d2_.25_0_t'); ceil_(b,q,-39.9,-24.1,y0,y1,top-.01,LIN); part(b,q,(-24.1,y1+.1),(-39.9,y1+.1),z,top,[],PLS,TIL,.04); duct(b,q,(-38.,-33.,z+4.8),(-38.,-19.,z+4.8),.26)
    for s_,(y,a) in enumerate(((-18.55,-pi/2),)): # a wall of round doors, half of them turning
        for i in range(8):
            with b.at((-38.8+i*1.06,y,z),Rz(a)):
                for j in(0,1):
                    c=[W,'PLAIN_cfe0dc_.4'][j]; zz=.52+j*1.02; b.boxes([(-.36,0,zz)],[(.70,1.0,.98)],c,bev=.02); ringo(b,(.005,0,zz),.30,.035,STL,Ry(pi/2),28 if q==0 else 12); 
                    if q==0: b.disc((-.02,0,zz),.285,DK,28,Ry(pi/2)); b.disc((.02,0,zz),.28,GLB,28,Ry(pi/2)); [b.boxes([(-.005,.13*math.cos(k*1.3+i),zz+.13*math.sin(k*1.3+i))],[(.01,.16,.10)],QLT[(i+k)%6],R=[Rx(k*.9+i)]) for k in range(4) if (i+j)%3]; b.boxes([(.0,-.2,zz+.41),(.0,.28,zz+.41)],[(.014,.40,.09),(.014,.22,.09)],DK); (i+j)%3 and b.boxes([(.006,.28,zz+.41)],[(.006,.14,.04)],CYA); b.lathe([(.03,0),(.03,.02),(0,.02)],STL,12,(.005,.06,zz+.41),R=Ry(pi/2))
                b.col((-.36,0,1.05),(.72,1.04,2.1)); i in(2,5) and fx(b,'use',(.95,0,0),pi,'wash',i); i%2==0 and fx(b,'spin',(-.02,0,.52),0.,'DRUM',6.,0.,0.) if False else None
    for i,y in enumerate((-23.,-26.4)): # tables to fold on
        with b.at((-33.6,y,z)): b.boxes([(0,0,.88)],[(3.4,1.1,.05)],OAK,bev=.01); b.boxes([(s*1.5,0,.44) for s in(1,-1)],[(.08,.9,.86)],STEEL); b.boxes([(0,0,.2)],[(3.,.9,.03)],OAK); b.col((0,0,.45),(3.4,1.1,.9)); i==0 and fx(b,'use',(.0,-1.1,0),pi/2,'fold'); q==0 and [b.boxes([(-1.35+j*.44,-.1+.12*(j%3),.925+.045*k)],[(.34,.30,.042)],QLT[(j+k*2+i)%6],bev=.008,R=[Rz(.04*k-.05)]) for j in range(7) for k in range(1+(j*5+i)%5)]
        for j in range(2): cart_(b,q,(-30.6+j*.9,y-1.4,z),j)
    for i,y in enumerate((-29.6,-31.,-32.4)): # lines under the ceiling, sheets of every colour
        b.rod((-39.6,y,z+2.9),(-24.4,y,z+2.9),.006,DK,4); n=6
        for j in range(n):
            if (i+j)%4==3: continue
            x=-38.6+j*2.3; w_=1.7; u=np.linspace(0,1,(9,3)[q]); v=np.linspace(0,1,(7,2)[q]); S_=np.array([[(x+w_*a_,y+.07*math.sin(a_*9+j)*c_+.10*c_*math.sin(a_*3+i),z+2.9-1.55*c_) for c_ in v] for a_ in u]); m=QLT[(i*2+j)%6]; b.sheet(S_,m,None,True,fix=1); b.sheet(S_,m,None,True,flip=True,fix=1)
    W_=['PLAIN_e7c7b0_.9','PLAIN_d99a86_.9','PLAIN_b9d0cf_.9','PLAIN_7fa9ae_.9']; painted(b,(-24.2,-33.84),(-39.84,-33.84),z,[(W_[0],[(0,0),(1,0),(1,1.5),(0,1.5)]),*[(W_[1+i%3],round_(.07+.123*i,1.5+.24*math.sin(i*2.2),.62+.2*(i%3),15.6)) for i in range(8)],*[('PLAIN_ece7dc_.85',round_(.055+.123*i,1.66+.24*math.sin(i*2.2),.16+.05*(i%3),15.6)) for i in range(8)]]) # soap bubbles along the end wall
    with b.at((-39.6,-26.,z)): b.boxes([(0,0,1.9),(0,0,1.45)],[(.36,4.4,.04)]*2,OAK); q==0 and [b.lathe([(.07,0),(.08,.02),(.08,.20),(.05,.26),(.03,.27),(.03,.32),(0,.32)],[TEA,LIN,OCH,RSE][(i+j)%4],12,(.0,-2.+.29*i,1.47+.45*j)) for i in range(14) for j in range(2) if (i*3+j)%5]
    for y_ in(-25.,-28.): ironing=[b.boxes([(-36.6,y_,z+.92)],[(.38,1.35,.05)],LIN,bev=.02),b.rods([(-36.75,y_-.45,z+.9),(-36.45,y_+.45,z+.9)],[(-36.45,y_+.45,z),(-36.75,y_-.45,z)],.016,STL,6),b.col((-36.6,y_,z+.46),(.4,1.3,.92)),b.boxes([(-36.6,y_+.42,z+.98)],[(.12,.24,.07)],TEA,bev=.03)]
    sofa(b,q,(-25.,-22.2,z),pi,2.4,TEA); table(b,q,(-26.4,-22.2,z),.35,.44,OAK); shelf_=books(b,q,(-24.6,-30.6,z),pi,2.,5,1.9,43); pot(b,q,(-25.,-20.2,z),'fern',.9,1,3); label(b,q,(-34.9,-18.45,z+2.5),-pi/2,'Whose sock is this? See the board',3.6,.3,OAK); vend(b,q,(-24.8,-28.,z),pi); npc(b,(-33.,-24.1,z),pi/2,'look'); fx(b,'sock',(-31.55,-22.72,z+.925),.7); fx(b,'use',(-31.5,-21.9,z),-pi/2,'sock'); npc(b,(-25.1,-22.6,z),pi,'wait') if False else None; [bulb(b,(x,y,z+4.)) for x,y in((-36,-22),(-28,-22),(-36,-29),(-28,-29))]
def cart_(b,q,p,k=0): # a basket on wheels
    with b.at(p,Rz(k*.7)): b.boxes([(0,0,.56)],[(.62,.46,.44)],'PLAIN_c9b084_.95',bev=.05); b.rods([(s*.26,t*.18,.34) for s in(1,-1) for t in(1,-1)],[(s*.26,t*.18,.08) for s in(1,-1) for t in(1,-1)],.014,STL,6); q==0 and ([b.lathe([(.045*math.cos(u),.045*math.sin(u)) for u in(-1.2,0,1.2)],DK,10,(s*.26,t*.18,.05),sharp=False) for s in(1,-1) for t in(1,-1)],[b.boxes([(-.12+.12*i,.06*(i%2),.80)],[(.22,.28,.10)],QLT[(k+i*2)%6],bev=.03,R=[Rz(i)@Rx(.2)]) for i in range(3)]); b.col((0,0,.4),(.62,.46,.8))
# ---------------------------------------------------------------- second gallery: a place to make, a place to look at, a place to sleep for guests
@shop((-32,14,14.5),20)
def maker(b,q):
    """the house workshop: wood, clay, strings; the rule on the door says sweep"""
    z=Z[2]; top=Z[3]-.6; y0,y1=-3.8,29.9
    if q==2: return
    floor_(b,-39.9,-24.,y0,y1,z,CC); ceil_(b,q,-39.9,-24.1,y0,y1,top-.01,LIN); part(b,q,(-24.1,y0),(-39.9,y0),z,top,[],BRW,PLS); duct(b,q,(-30.,-3.,z+4.6),(-30.,29.,z+4.6),.30); [strip_(b,q,x-1.,x+1.,-3.,29.,top,9) for x in(-36.,-26.6)]; [b.boxes([(-32.,y,top-.16) for y in np.arange(-1.,29.,3.)],[(15.7,.14,.3)],STEEL)]
    [bench_(b,q,(x,y,z),a,2.8,s) for x,y,a,s in((-37.,24.,0.,1),(-37.,18.,0.,2),(-32.4,21.,pi/2,3))]; fx(b,'use',(-31.2,22.4,z),-pi*.75,'craft')
    b.sheet(A([(-39.86,13.,z+.9),(-39.86,13.,z+2.7)],[(-39.86,27.,z+.9),(-39.86,27.,z+2.7)]),'PLAIN_b59a72_.9',None,False,to=(-30,20,z+1)) if False else None
    for i,y in enumerate((4.2,7.)): # two potter's wheels
        with b.at((-36.6,y,z)): b.lathe([(.34,0),(.34,.42),(.40,.46),(.40,.52),(.30,.52),(.30,.48),(0,.48)],STEEL,(26,10)[q],(0,0,0)); b.lathe([(.16,.50),(.17,.53),(0,.54)],DK,24,(0,0,0)); b.lathe([[(.05,.54),(.10,.60),(.12,.70),(.08,.78),(.09,.80),(.07,.78)],[(.09,.54),(.10,.60),(.05,.62),(0,.60)]][i],'PLAIN_a5683f_.45',28,(0,0,0),sharp=False); b.col((0,0,.3),(.8,.8,.6)); stool(b,q,(.75,0,-.06),WLT); i==0 and fx(b,'use',(.9,.5,0),pi*1.2,'clay')
    with b.at((-39.5,5.6,z)): # shelves of what has been fired and what has not
        b.boxes([(0,0,.3+.42*i) for i in range(6)],[(.5,5.,.03)],OAK); b.boxes([(0,s*2.5,1.25) for s in(1,-1)],[(.5,.05,2.5)],OAK); b.col((0,0,1.25),(.5,5.,2.5)); r=np.random.default_rng(2)
        if q==0: [b.lathe([(.05*k_,0),(.08*k_,.05*h_),(.085*k_,.12*h_),(.05*k_,.18*h_),(.055*k_,.20*h_),(.045*k_,.19*h_)],(CLAY+[CER,TEA,'PLAIN_a5683f_.8'])[int(r.integers(8))],14,(0,-2.2+j*.37,.317+.42*i),sharp=False) for i in range(6) for j in range(13) for k_,h_ in((r.uniform(.8,1.4),r.uniform(.5,1.5)),) if r.random()<.8]
    with b.at((-38.6,-1.8,z),Rz(pi/4)): b.lathe([(.62,0),(.62,1.5),(.50,1.72),(.2,1.78),(.2,1.80),(0,1.8)],'MEGA_a9694c_.82_0_b',(28,12)[q]); b.rod((0,0,1.78),(0,0,4.9),.16,STEEL,12); b.disc((.625,0,.9),.18,'EMIT_ff8a3a_1.6',18,Ry(pi/2)); ringo(b,(.63,0,.9),.20,.02,DK,Ry(pi/2)); b.col((0,0,.9),(1.2,1.2,1.8))
    skiff(b,q,(-29.4,9.6,z+.72),pi/2); b.boxes([(-29.4,9.6,z+.016)],[(3.,5.8,.010)],'PLAIN_9aa09c_.9'); loom(b,q,(-37.9,11.,z),0.); loom(b,q,(-37.9,14.2,z),0.); lathe_(b,q,(-25.4,15.6,z),pi)
    q<2 and [b.lathe([(.05,0),(.09,.02),(.10,.10),(.07,.20),(.03,.24)],QLT[i%6],(12,7)[q],(-39.5,10.2+.26*i,z+2.1+.02*(i%2)),sharp=False) for i in range(18)]; b.boxes([(-39.56,12.5,z+2.08)],[(.34,5.,.035)],OAK)
    with b.at((-32.,2.2,z)): b.boxes([(0,0,.84)],[(1.6,3.,.07)],OAK,bev=.012); b.boxes([(sx*.66,sy*1.3,.41) for sx in(1,-1) for sy in(1,-1)],[(.10,.10,.82)],STEEL); b.boxes([(0,0,.22)],[(1.4,2.8,.03)],OAK); b.col((0,0,.44),(1.6,3.,.88)); q==0 and [ship_(b,(-.45+.45*(i%3),-1.1+.55*i,.875),(i*7)%9+20,.8) for i in range(4)]; q==0 and [b.boxes([(.4-.3*(i%4),-1.2+.21*i,.886)],[(.05+.02*(i%3),.22,.02)],[RSE,STL,OAK,DK,TEA][i%5],R=[Rz(i*.9)]) for i in range(12)] # a table of broken toys that are being mended
    q==0 and [b.boxes([(-24.2,12.+.36*i,z+1.9-.05*(i%3))],[(.03,.05+.02*(i%2),.5+.14*(i%3))],[OAK,STL,WDK][i%3]) for i in range(7)]
    # strings: half a viola, a wall of fiddles
    with b.at((-28.2,-1.6,z),Rz(pi/2)): b.boxes([(0,0,.86)],[(.9,2.8,.07)],OAK,bev=.01); b.boxes([(sx*.36,sy*1.25,.42) for sx in(1,-1) for sy in(1,-1)],[(.09,.09,.84)],OAK); b.col((0,0,.45),(.9,2.8,.9)); q==0 and [b.boxes([(-.1+.1*(i%3),-1.1+i*.28,.91)],[(.06,.22,.04)],[WLT,OAK,'PLAIN_7d3a1a_.3'][i%3],R=[Rz(i*.8)]) for i in range(8)]
    for i in range(5): cello(b,q,(-33.+i*.9 if False else -25.6-i*1.0,-3.35,z+1.5+.0*i),pi/2) if i<4 and q==0 else None
    b.boxes([(-27.1,-3.6,z+2.95)],[(4.6,.10,.06)],OAK); fx(b,'use',(-28.2,-.2,z),-pi/2,'lutes')
    b.boxes([(-25.,y,z+.5+.55*i) for y in(23.,) for i in range(4)],[(.9,5.,.05)],STEEL); b.boxes([(-25.,23.+s*2.5,z+1.1) for s in(1,-1)],[(.9,.06,2.2)],STEEL); b.col((-25.,23.,z+1.1),(.9,5.,2.2)); r=np.random.default_rng(7); q<2 and [b.boxes([(-25.+r.uniform(-.1,.1),21.+r.uniform(-.1,2.4),z+.55+.55*i+.03*j)],[(.16+.1*r.random(),r.uniform(1.2,2.2),.03)],['MEGA_b08c62_.6_0_o','MEGA_8a5f3c_.6_0_o','MEGA_d6bd95_.6_0_o'][int(r.integers(3))]) for i in range(4) for j in range((9,4)[q])]
    label(b,q,(-32.6,y0+.12,z+3.8),pi/2,'Make it. Mend it. Sweep',4.2,.44,OAK); npc(b,(-35.6,23.,z),pi,'fix'); npc(b,(-35.2,4.2,z),pi,'fix'); npc(b,(-28.8,-.3,z),-pi/2,'fix'); [bulb(b,(x,y,z+4.2)) for x,y in((-36,24),(-36,14),(-36,4),(-27,22),(-27,11),(-27,0))]
@shop((32,14,14.5),20)
def pictures(b,q):
    """the picture room: a screen, forty cushions, and a shelf of films somebody carried eighty-six light-years"""
    z=Z[2]; top=Z[3]-.6; y0,y1=-3.8,29.9; PLUM='PLAIN_4a2f3f_.95'
    if q==2: return
    floor_(b,24.,39.9,y0,y1,z,'PLAIN_5a3a42_.97'); ceil_(b,q,24.1,39.9,y0,y1,top-.01,'PLAIN_2b2630_.95'); part(b,q,(39.9,y0),(24.1,y0),z,top,[],PLUM,PLS)
    for i,(ti,k) in enumerate((('The Long Way Round',1),('Bread, Part Two',4),('A Dog in Orbit',10),('Salt and Starlight',9),('The Last Bus to Titan',6),('Nobody Saw the Comet',14))): poster(b,q,(24.17,4.9+1.6*i,z+2.0),0.,k,ti)
    if q==0: g=np.random.default_rng(6); [b.disc((g.uniform(24.6,39.5),g.uniform(-3.,29.5),top-.03),.010+.016*g.random()**3,'EMIT_fff1d0_2.6',6,Rx(pi)) for _ in range(150)]
    # five long steps towards the back, soft
    for i in range(5): y=8.4+i*3.; b.boxes([(33.4,y+ (29.9-y)/2 if False else y+1.5,z+.16*(i+1)-.16*(i+1)/2)],[(12.8,3.,.16*(i+1)*2 if False else .16*(i+1))],'PLAIN_6a434c_.97',bev=.01); b.col((33.4,y+1.5,z+.08*(i+1)),(12.8,3.,.16*(i+1)))
    for i in range(5):
        for j in range(4): x=28.9+j*3.1; y=10.4+i*3.; zz=z+.16*(i+1); sofa(b,q,(x,y,zz),-pi/2,2.3,[RSE,'PLAIN_8a5a3a_.95',GRV,'PLAIN_6a4a6a_.95'][(i+j)%4]); q==0 and b.boxes([(x+.6*(j%2*2-1),y-.1,zz+.62)],[(.42,.16,.38)],QLT[(i*3+j)%6],bev=.06,R=[Rz(.4*(j%3-1))@Rx(.25)])
    fx(b,'film',(32.,y0+.16,z+2.75),pi/2,10.4,4.4); b.boxes([(32.,y0+.10,z+2.75)],[(10.8,.08,4.8)],BLK); [drapes(b,q,(x0_,y0+.5),(x1_,y0+.5),z+.05,z+5.0,'PLAIN_7a2f34_.9',.5,2) for x0_,x1_ in((24.3,26.4),(37.6,39.7))]
    for i,y in enumerate(np.arange(0.,29.,4.8)): b.boxes([(39.84,y,z+2.2)],[(.08,1.6,2.2)],[PLUM,'PLAIN_5f3f4c_.95'][i%2],bev=.02); lampion(b,q,(39.5,y+2.4,z+2.6),.01,'EMIT_ffb070_1.4',.10) if y<27 else None
    with b.at((25.,2.6,z),Rz(0)): b.boxes([(0,0,.5)],[(.7,2.6,1.)],WDK,bev=.03); b.boxes([(0,0,1.03)],[(.8,2.7,.05)],BRS,bev=.01); b.boxes([(.0,.6,1.36)],[(.5,.7,.62)],GL); b.boxes([(0,.6,1.70)],[(.56,.76,.08)],HU[0],bev=.02); b.col((0,0,.8),(.8,2.7,1.6)); q==0 and [b.lathe([(.022*math.cos(u),.022*math.sin(u)) for u in(-1.2,-.2,.8)],'PLAIN_f4e6b8_.8',6,(.17*math.cos(k*2.4)*math.sqrt(k/120),.6+.28*math.sin(k*2.4)*math.sqrt(k/120),1.10+.12*((k*7)%10)/10),sharp=False) for k in range(120)]; fx(b,'use',(.95,0,0),pi,'film')
    books(b,q,(24.5,17.,z),0.,4.,6,2.6,51); label(b,q,(24.25,-.6,z+3.),0.,'The Picture Room. Tonight: everything again',3.8,.34,WDK); [npc(b,(x,y,z),a,'look') for x,y,a in((26.6,4.8,pi),)]; [bulb(b,(x,y,z+4.)) for x,y in((30,2),(28,14),(36,14),(28,25),(36,25))]
# ---------------------------------------------------------------- the top of the wings: gardens over the street
@shop((-32,-2,19),36)
def beds_(b,q): # the west roof: what the house eats, and the bees
    z=Z[3]
    if q==2: return
    for i in range(7):
        y=-30.+i*8.6
        for s in(1,-1):
            x=-32.+s*3.9; b.boxes([(x,y+2.9*t,z+.26) for t in(1,-1)],[(5.2,.07,.52)]*2,OAK); b.boxes([(x+2.6*t,y,z+.26) for t in(1,-1)],[(.07,5.8,.52)]*2,OAK); b.boxes([(x,y,z+.42)],[(5.1,5.7,.08)],SOIL); b.col((x,y,z+.26),(5.3,5.9,.52)); crop(b,q,x,y,z+.46,4.8,5.4,(i*2+(s>0))%7,i*3+s)
    b.boxes([(-26.0,-2.,z+.015)],[(3.2,62.,.03)],WLT) if False else None
    with b.at((-25.6,27.4,z)): # the hives
        for i in range(4): y=-i*1.2; b.boxes([(0,y,.42+.24*j) for j in range(3)],[(.50,.44,.23)],[['PLAIN_d9b36a_.8','PLAIN_dfe3da_.8','PLAIN_7fa095_.8','PLAIN_c97a5a_.8'][i]]*1 and ['PLAIN_d9b36a_.8','PLAIN_dfe3da_.8','PLAIN_7fa095_.8','PLAIN_c97a5a_.8'][i],bev=.012); b.boxes([(0,y,1.05)],[(.58,.52,.06)],STL,bev=.01); b.boxes([(0,y,.15)],[(.46,.40,.28)],OAK); b.boxes([(-.262,y,.34)],[(.02,.30,.03)],DK); b.col((0,y,.55),(.5,.44,1.1)); fx(b,'bees',(-.5,y,.5),0.)
    b.boxes([(-24.4+.0,-24.,z+.02)],[(.01,.01,.01)],OAK); glasswall_=None
    with b.at((-33.,29.0,z)): [b.boxes([(0,0,.45)],[(3.4,.5,.06)],OAK,bev=.01),b.boxes([(s*1.5,0,.22) for s in(1,-1)],[(.08,.46,.44)],OAK),b.col((0,0,.24),(3.4,.5,.48))]; fx(b,'use',(0,-.9,0),pi/2,'beds')
    npc(b,(-32.,-4.4,z),pi/2,'gardener'); npc(b,(-32.,12.6,z),-pi/2,'gardener')
def crop(b,q,x,y,z,w,l,k,seed): # one bed: rows of one kind
    g=np.random.default_rng(seed+50); rows=(5,3)[q]; n=(9,4)[q]
    for i in range(rows):
        for j in range(n):
            p=(x-w/2+w*(i+.5)/rows,y-l/2+l*(j+.5)/n,z)
            if k==0: rosette(b,q,p,.34,int(g.integers(99)),(9,5)[q],(G_[1],G_[3]))
            elif k==1: b.rod(p,(p[0],p[1],z+1.5),.012,OAK,4); leafs(b,(p[0],p[1],z+.55),.34,j+i); leafs(b,(p[0],p[1],z+1.15),.28,j*2+i); q==0 and [b.lathe([(.035*math.cos(u),.035*math.sin(u)) for u in(-1.3,-.4,.5,1.3)],['PLAIN_d0402a_.4','PLAIN_e0772f_.4','PLAIN_b9b54a_.4'][t%3],8,(p[0]+.12*math.cos(t*2.1+j),p[1]+.12*math.sin(t*2.1+j),z+.5+.24*t),sharp=False) for t in range(4)]
            elif k==2: reeds(b,q,p,.10,.62,(14,6)[q],seed*7+j+i*9)
            elif k==3: b.lathe([(.15*math.cos(u),.12*math.sin(u)+.10) for u in np.linspace(-1.4,1.4,(7,4)[q])],['PLAIN_d98a2f_.6','PLAIN_c9762a_.6','PLAIN_8a9a4a_.6'][j%3],(14,7)[q],p,sharp=False) if (i+j)%2 else leafs(b,(p[0],p[1],z+.1),.4,j)
            elif k==4: leafs(b,(p[0],p[1],z+.2),.30,j+i*3); q==0 and [b.lathe([(0,0),(.05,.02),(.03,.045),(0,.04)],HU[(seed+t+j)%8],8,(p[0]+.12*math.cos(t*2.4),p[1]+.12*math.sin(t*2.4),z+.40+.05*t),sharp=False) for t in range(3)]
            elif k==5: [b.boxes([(p[0]+dx,p[1],z+.16)],[(.02,.05,.34)],LEAF[1],R=[Ry(dx*3)]) for dx in(-.06,0,.06)]
            else: leafs(b,(p[0],p[1],z+.14),.32,j*5+i)
@shop((32,-2,19),36)
def lawn_(b,q): # the east roof: grass, hammocks, a long table under a vine, a glass to look through
    z=Z[3]
    if q==2: return
    P=rr(13.,34.,3.,4,(31.9,-12.)); b.poly(np.column_stack([P,np.full(len(P),z+.05)]),GRA); wall(b,P,z,z+.05,OAK)
    for i,(x,y) in enumerate(((27.6,-25.),(36.6,-22.),(28.,-12.),(36.4,-6.),(27.8,0.))): palms(b,q,(x,y,z+.05),.9,.55,i%3,.5)
    for i,(p,r) in enumerate((((27.6,-25.),(36.6,-22.)),((28.,-12.),(36.4,-6.)))): # hammocks between the trees
        p,r=A(*p),A(*r); m=(p+r)/2; d=(r-p)/np.linalg.norm(r-p); nn=A(-d[1],d[0]); u=np.linspace(-1.35,1.35,(15,5)[q]); v=np.linspace(-.5,.5,(7,3)[q]); S_=np.array([[(*(m+d*a_+nn*c_*(1-.25*(a_/1.35)**2)),z+.62+.42*(a_/1.35)**2+.28*(c_/.5)**2*(1-.5*abs(a_/1.35))) for c_ in v] for a_ in u]); b.sheet(S_,QLT[i*2],None,True,fix=1); b.sheet(S_,QLT[i*2],None,True,flip=True,fix=1); [b.rods([(*(m+d*s*1.35+nn*c_*.75),z+1.06) for c_ in(-.5,0,.5)],[(*(m+d*s*(np.linalg.norm(r-p)/2)),z+1.75)]*3,.008,LIN,4) for s in(1,-1)]; b.col((*m,z+.45),(2.,.8,.7),Rz(math.atan2(d[1],d[0]))); fx(b,'use',(*(m-nn*.95),z+.05),math.atan2(nn[1],nn[0]),'hammock',i)
    with b.at((31.6,14.,z)): # the pergola
        b.boxes([(sx*3.4,y,1.35) for sx in(1,-1) for y in(-6.,0.,6.)],[(.14,.14,2.7)],OAK); [b.col((sx*3.4,y,1.35),(.16,.16,2.7)) for sx in(1,-1) for y in(-6.,0.,6.)]; b.boxes([(sx*3.4,0,2.78) for sx in(1,-1)],[(.12,13.,.18)]*2,OAK); b.boxes([(0,-6.2+i*.78,2.92) for i in range(17)],[(7.6,.07,.14)],OAK)
        b.boxes([(0,0,.73)],[(1.1,9.,.06)],OAK,bev=.01); b.boxes([(0,y,.36) for y in(-3.6,0,3.6)],[(.8,.1,.7)],STEEL); b.col((0,0,.38),(1.1,9.,.76)); [chair(b,q,(s*.95,y,0),pi if s>0 else 0.,OAK,[TEA,OCH,RSE,GRV][(i+(s>0)*2)%4]) for s in(1,-1) for i,y in enumerate(np.linspace(-3.8,3.8,7))]; r=np.random.default_rng(12)
        for i in range((70,16)[q]): x_,y_=r.uniform(-3.6,3.6),r.uniform(-6.3,6.3); leafs(b,(x_,y_,2.96),.36+.2*r.random(),i)
        [leafs(b,(sx*3.36,y,.4+.45*j),.28,j+int(y)) for sx in(1,-1) for y in(-6.,0.,6.) for j in range(5)]
        if q==0:
            for i in range(26): x_,y_=r.uniform(-3.,3.),r.uniform(-6.,6.); [b.lathe([(.017*math.cos(u),.017*math.sin(u)) for u in(-1.2,0,1.2)],'PLAIN_5a2f5e_.35',7,(x_+.03*math.cos(t*2.4),y_+.03*math.sin(t*2.4),2.76-.028*t),sharp=False) for t in range(9)]
        hang(b,q,(-3.3,-6.,2.6),(3.3,6.,2.6),12,.2); hang(b,q,(3.3,-6.,2.6),(-3.3,6.,2.6),12,.2); bulb(b,(0,-3.,2.5)); bulb(b,(0,3.,2.5))
    with b.at((36.2,26.6,z)): b.lathe([(.5,0),(.5,.10),(.16,.16),(.13,1.2),(.2,1.26),(0,1.26)],STEEL,(20,8)[q]); b.rod((-.5,-.2,1.40),(.7,.28,1.86),.11,W,16,cap=True); b.rod((.7,.28,1.86),(.86,.345,1.92),.14,BRS,16,cap=True); b.rod((-.66,-.264,1.34),(-.5,-.2,1.40),.05,DK,12,cap=True); b.col((0,0,.9),(.6,.6,1.8)); fx(b,'use',(-1.1,-.45,0),.4,'glassup')
    with b.at((31.,-31.,z)): [b.boxes([(0,0,.45)],[(4.,.5,.06)],OAK,bev=.01),b.boxes([(s*1.8,0,.22) for s in(1,-1)],[(.08,.46,.44)],OAK),b.col((0,0,.24),(4.,.5,.48))]; [fx(b,'seat',(x_,0,.49),pi/2) for x_ in(-1.3,0.,1.3)]
@shop((0,-28,20.5),24)
def quietroom(b,q):
    """over the third roof: a room round three sides of glass, a fireplace of light, nobody speaks loudly"""
    z=Z[3]; top=ZT-.62
    if q==2: return
    floor_(b,-19.9,19.9,YC+.1,-20.1,z,OAK); raft(b,q,(0,-28.),34.,13.,z+4.4,top,ASH,WRM,.55); part(b,q,(-TX,YC+.16),(TX,YC+.16),z,top,[],PLS,PLS,.04)
    for i,x in enumerate((-14.4,-5.,5.,14.4)): rugs(b,q,(x,-26.6,z),0.,5.,6.,i); sofa(b,q,(x,-29.4,z),pi/2,3.,[GRV,RSE,TEA,OCH][i]); sofa(b,q,(x-1.9,-25.4,z),0.,1.2,[OCH,TEA,RSE,GRV][i]); table(b,q,(x,-27.,z),.5,.42,OAK); standlamp(b,q,(x+2.,-29.8,z))
    books(b,q,(-12.6,YC+.38,z),pi/2,9.,8,3.3,61); books(b,q,(12.6,YC+.38,z),pi/2,9.,8,3.3,62); fx(b,'use',(-12.6,YC+1.5,z),-pi/2,'catalog') if False else None
    with b.at((0,YC+.5,z),Rz(pi/2)): b.boxes([(-.1,0,1.2)],[(.8,4.6,2.4)],'MEGA_a9694c_.82_0_b'); b.boxes([(.31,0,.72)],[(.03,2.6,.9)],BLK); b.boxes([(0,0,2.46)],[(1.1,5.,.12)],OAK,bev=.02); b.col((-.05,0,1.25),(.9,4.6,2.5)); q==0 and [b.boxes([(.34,-1.1+i*.2,.34+.12*math.sin(i*1.7))],[(.01,.10,.34+.22*math.sin(i*1.7))],'EMIT_ff9a4a_2') for i in range(12)]; fx(b,'use',(1.5,0,0),pi,'hearth'); frame_(b,q,(.33,0,3.4),0.,2.2,1.4,71)
    [pot(b,q,(x,-21.4,z),k,1.2,i,i*2) for i,(x,k) in enumerate(((-18.8,'palm'),(-9.6,'bigleaf'),(9.6,'fern'),(18.8,'palm')))]; [npc(b,(x,-22.6,z),pi/2,'look') for x in(-5.,7.)]; [bulb(b,(x,-27.,z+3.8)) for x in(-14,-5,5,14)]
# the landings of the tower on the two galleries
@shop((0,-28,9),22)
def landings(b,q):
    if q==2: return
    for k in(1,2):
        z=Z[k]; top=Z[k+1]-(.45 if k<2 else .6); floor_(b,-19.9,19.9,YC+.1,-20.1,z,CRP if k==2 else 'MEGA_9c6a50_.55_0_t'); ceil_(b,q,-19.9,19.9,YC+.1,-20.1,top-.01,LIN); strip_(b,q,-8.,8.,-32.,-21.,top,3)
        NM=[['Okafor','Lindqvist','Sato and Bell','Moreau'],['Haddad','The Pereiras','Novak','Ito']][k-1]
        for i,x in enumerate((-9.4,9.4)): part(b,q,(x,YC+.1),(x,-20.1),z,top,[],[PLS,BRW][k-1],[PLS,BRW][k-1]); 
        for i,(x,y,a) in enumerate(((-9.3,-32.6,0.),(-9.3,-25.,0.),(9.3,-32.6,pi),(9.3,-25.,pi))): homedoor(b,q,(x,y,z),a,NM[i],NM[i],i+k)
        rugs(b,q,(0,-27.6,z),pi/2,2.6,9.,k+2); [pot(b,q,(x,-21.3,z),k_,1.,i,i+k) for i,(x,k_) in enumerate(((-8.4,'bigleaf'),(8.4,'palm')))]; sofa(b,q,(-5.6,-21.3 if False else -29.,z),0.,2.,[TEA,RSE][k-1]) if False else None; lampion(b,q,(0,-26.,z+3.4),1.6,r=.34); [bulb(b,(x,-27.,z+4.)) for x in(-5,5)]; wallart(b,q,(-9.22,-30.6),(-9.22,-27.),z,2.6,80+k,'pf',bay=3.); label(b,q,(0,YC+.3,z+3.6),pi/2,['First gallery','Second gallery'][k-1],2.4,.34,OAK)
        for s in(1,-1): [floor_(b,s*9.5 if s>0 else -19.9,19.9 if s>0 else -9.5,YC+.1,-20.1,z+.004,OAK)]
# homes behind the galleries: their doors, what stands in front of them
@shop((0,4,11),44)
def galleries(b,q):
    if q==2: return
    N2=[('Baptiste',-9.),('Rao and Finn',-16.4),('Zielinski',-23.),('Aster Kim',-30.)]
    for s in(1,-1):
        for i,(nm,y) in enumerate(N2): homedoor(b,q,(s*(XI-.35),y-2.3,Z[2]),pi if s>0 else 0.,nm+('' if s>0 else ', west'),nm if s>0 else ['Abebe','Castellanos','Tove and Nils','Mirza'][i],i+(s>0)*2)
        b.boxes([(s*(XI+.3),-20.,Z[2]+2.)],[(.02,.02,.02)],PLS)
    for k in(1,2):
        for s in(1,-1):
            for i,y in enumerate((-14.,-3.2,7.,14.,20.4,27.6)):
                x=s*(GX+.75); j=(i*3+k*2+(s>0))%7
                if j==0: bike(b,q,(s*(XI-.75),y,Z[k]),pi/2,i+k)
                elif j in(1,4): pot(b,q,(x+s*.1,y,Z[k]),['fern','bigleaf','agave','reed'][(i+k)%4],.75,i,i*3+k)
                elif j==2: b.boxes([(s*(XI-.55),y,Z[k]+.42)],[(.42,1.5,.05)],OAK,bev=.01); b.boxes([(s*(XI-.55),y+t*.6,Z[k]+.2) for t in(1,-1)],[(.36,.05,.40)],OAK); b.col((s*(XI-.55),y,Z[k]+.22),(.42,1.5,.44)); [fx(b,'seat',(s*(XI-.55),y+t,Z[k]+.46),pi if s>0 else 0.) for t in(-.4,.4)]
                elif j==3: greens(b,q,(s*(XI-.5),y,Z[k]),pi if s>0 else 0.,1.8,1.5,i+k)
                elif j==5: q<2 and folded(b,q,(s*(GX-.02),y,Z[k]+1.12),0.,1.4,.5,i,2) if False else pot(b,q,(x,y,Z[k]),'cactus',.6,i,i)
                else: crates(b,q,(s*(XI-.6),y,Z[k]),pi/2,2,i)
        [bulb(b,(s*(GX+1.3),y,Z[k]+4.6)) for s in(1,-1) for y in(-10.,6.,22.)]
# ---------------------------------------------------------------- the court: what all the windows look at
@shop((0,12,1.5),46)
def garden(b,q):
    z=Z[0]
    # the pond: reeds, lilies, a plank across it, a heron who is paid in fish
    t=np.linspace(0,2*pi,(61,31,15)[q])[:-1]; R_=5.4+.9*np.sin(2*t+.6)+.55*np.sin(3*t+2.); P=np.column_stack([8.6+R_*1.05*np.cos(t),2.4+R_*.92*np.sin(t)]); Q=off(P,.5)
    hole_=None; wall(b,P,z,z+.34,'MEGA_9a958a_.8_0_c',Q); ring(b,Q,P,z+.34,'MEGA_9a958a_.8_0_c') if False else ring(b,Q*.985+A(8.6,2.4)*.015,Q,z+.34,'MEGA_9a958a_.8_0_c'); wall(b,Q[::-1],z,z+.34,'MEGA_9a958a_.8_0_c'); b.poly(np.column_stack([Q,np.full(len(Q),z+.20)]),'MEGA_31565a_.06_0_q')
    for i in range(0,len(P),max(1,len(P)//24)): d_=A(math.cos(t[i]),math.sin(t[i])); b.col((*(Q[i]*.9+P[i]*.1),z+.17),(1.5,.55,.36),Rz(t[i]+pi/2))
    q==0 and [b.boxes([(*(P[i]+A(math.cos(t[i]),math.sin(t[i]))*.16),z+.13+.05*(i%3))],[(.7+.3*(i%2),.5,.34+.08*(i%3))],['MEGA_8f8a80_.85_0_c','MEGA_a39c8e_.85_0_c'][i%2],bev=.10,R=[Rz(t[i]+.4*math.sin(i*3))]) for i in range(0,len(P),3)]
    if q<2:
        g=np.random.default_rng(6); [reeds(b,q,(8.6+4.7*math.cos(a_)*1.02,2.4+4.2*math.sin(a_),z+.18),.45,1.7,(40,14)[q],i) for i,a_ in enumerate((.4,.75,1.1,3.6,3.95))]
        for i in range((26,9)[q]): a_=2.2+1.3*g.random()+ (2.8 if i%3==0 else 0); r_=2.+2.1*g.random(); p=(8.6+r_*math.cos(a_),2.4+r_*math.sin(a_),z+.215); s=g.uniform(.16,.30); u=np.linspace(.25,2*pi-.25,(13,7)[q]); b.add([p]+[(p[0]+s*math.cos(v+i),p[1]+s*math.sin(v+i),p[2]+.004) for v in u],[[0,k+1,k+2] for k in range(len(u)-1)],np.zeros((len(u)+1,2)),LEAF[i%3]); q==0 and i%5==0 and [b.boxes([(p[0]+.05*math.cos(k*1.05),p[1]+.05*math.sin(k*1.05),p[2]+.06)],[(.09,.04,.012)],'PLAIN_f4dfe6_.6',bev=.004,R=[Rz(k*1.05)@Ry(-.75)]) for k in range(6)]
    # lawn with a winding path; an old plum tree with a seat round it and a swing
    for c,w,l,r in(((-9.6,-1.,0),17.,20.,5.),((-9.,18.6,0),19.,13.,4.),((11.4,18.6,0),14.,13.,4.)): P2=rr(w,l,r,4,c[:2]); b.poly(np.column_stack([P2,np.full(len(P2),z+.035)]),GRA); q<2 and wall(b,P2,z,z+.06,'MEGA_9a958a_.8_0_c',off(P2,.10) if False else P2)
    tree(-9.6,-1.4,z+.03,0,1.5); b.col((-9.6,-1.4,1.5),(.7,.7,3.)); RN=(24,12,6)[q]; u=np.linspace(0,2*pi,RN+1); [b.boxes([(-9.6+1.25*math.cos(v),-1.4+1.25*math.sin(v),z+.47)],[(.52,.34,.05)],OAK,R=[Rz(v)]) for v in u[:-1]]; q<2 and b.rods([(-9.6+1.25*math.cos(v),-1.4+1.25*math.sin(v),z+.03) for v in u[:-1:3]],[(-9.6+1.25*math.cos(v),-1.4+1.25*math.sin(v),z+.45) for v in u[:-1:3]],.03,STEEL,6)
    for v in np.arange(8)*pi/4: q==0 and fx(b,'seat',(-9.6+1.25*math.cos(v),-1.4+1.25*math.sin(v),z+.49),v); b.col((-9.6+1.25*math.cos(v),-1.4+1.25*math.sin(v),z+.24),(.5,.9,.48),Rz(v))
    with b.at((-15.6,4.4,z)): b.rods([(sx*1.7,sy*.8,0) for sx in(1,-1) for sy in(1,-1)],[(sx*1.45,0,2.7) for sx in(1,-1) for sy in(1,-1)],.06,OAK,8); b.rod((-1.7,0,2.7),(1.7,0,2.7),.07,OAK,8); [fx(b,'swing',(x,0,2.64),0.,i) for i,x in enumerate((-.75,.75))] if q==0 else None; [b.col((sx*1.6,0,1.3),(.2,1.4,2.6)) for sx in(1,-1)]
    q==0 and [fx(b,'use',(-15.6+x,5.5,z),-pi/2,'swing',i) for i,x in enumerate((-.75,.75))]
    # the sand, with a climbing hill and a slide
    P3=rr(8.,6.,1.6,4,(11.8,18.8)); b.poly(np.column_stack([P3,np.full(len(P3),z+.10)]),SANDM); wall(b,P3,z,z+.30,OAK,off(P3,.0)); wall(b,off(P3,-.16)[::-1],z,z+.30,OAK); ring(b,off(P3,-.16),P3,z+.30,OAK); [b.col((11.8+sx*3.95,18.8,z+.15),(.2,5.,.3)) for sx in(1,-1)]; [b.col((11.8,18.8+sy*2.95,z+.15),(7.,.2,.3)) for sy in(1,-1)]
    if q<2:
        toys(b,q,(10.4,18.2,z+.10),12,1.2,9); u=np.linspace(0,pi/2,(8,4)[q]); b.lathe([(1.5*math.cos(v),1.3*math.sin(v)) for v in u],'PLAIN_3f8f9a_.7',(28,12)[q],(13.9,19.4,z+.08),sharp=False); b.col((13.9,19.4,.6),(2.,2.,1.2)); q==0 and [b.lathe([(.08,-.02),(.07,.05),(0,.06)],HU[i%8],8,(13.9+1.5*math.cos(e_)*math.cos(a_),19.4+1.5*math.cos(e_)*math.sin(a_),z+.08+1.3*math.sin(e_)),R=Rz(a_)@Ry(pi/2-e_)) for i,(a_,e_) in enumerate(((3.,.2),(3.3,.5),(2.8,.8),(3.2,1.1),(4.2,.3),(4.5,.7),(1.4,.3),(1.2,.7)))]; S_=np.array([[(13.9+x_,19.4-.3-s_*2.6,z+1.36-1.16*(s_**.8)+.10*abs(x_/.3)**2) for x_ in(-.3,-.15,0,.15,.3)] for s_ in np.linspace(0,1,9)]); b.sheet(S_,STL,None,True,fix=1); b.sheet(S_,STL,None,True,flip=True,fix=1)
    # long tables, the oven of clay, lanterns over everything
    for i,(x,y) in enumerate(((-14.,16.),(-10.,16.),(-6.,16.))):
        b.boxes([(x,y,z+.74)],[(1.,5.,.06)],OAK,bev=.01 if q==0 else 0); b.boxes([(x+s*.95,y,z+.45) for s in(1,-1)],[(.34,4.8,.05)],OAK); q<2 and b.boxes([(x+dx,y+dy,z+h/2) for dy in(-1.9,1.9) for dx,h in((0,.72),(.95,.44),(-.95,.44))],[(.08 if h<.5 else .7,.10,h) for dy in(-1.9,1.9) for dx,h in((0,.72),(.95,.44),(-.95,.44))],STEEL); b.col((x,y,z+.38),(1.,5.,.76)); [b.col((x+s*.95,y,z+.23),(.34,4.8,.46)) for s in(1,-1)]; q==0 and [fx(b,'seat',(x+s*.95,y+dy,z+.48),pi if s>0 else 0.) for s in(1,-1) for dy in(-1.8,-.9,0.,.9,1.8)]
        if q==0: r=np.random.default_rng(i); [b.lathe([(.05,0),(.10,.012),(.105,.018),(0,.01)],[CER,TEA,OCH][(i+j)%3],16,(x+.3*(j%2*2-1),y-1.9+j*.55,z+.77)) for j in range(8) if r.random()<.7]; b.lathe([(.07,0),(.10,.06),(.06,.17),(.075,.20)],CLAY[i],16,(x,y+.3,z+.77)); leafs(b,(x,y+.3,z+.94),.34,i+2)
    if q<2:
        with b.at((-17.6,21.4,z),Rz(-pi/5)): b.boxes([(0,0,.45)],[(2.1,2.1,.90)],BRK); b.lathe([(.92*math.cos(v),.92*math.sin(v)) for v in np.linspace(0,1.57,(10,5)[q])],'PLAIN_c98f62_.9',(30,12)[q],(0,0,.90),sharp=False); b.boxes([(.90,0,1.12)],[(.22,.62,.44)],BRK,bev=.02); b.boxes([(1.005,0,1.10)],[(.02,.46,.32)],'EMIT_ff8a3a_1.8'); b.rod((-.3,0,1.7),(-.3,0,2.9),.11,'PLAIN_c98f62_.9',12); b.boxes([(1.25,0,.86)],[(.5,2.1,.06)],STO); b.col((0,0,.95),(2.1,2.1,1.9)); fx(b,'use',(2.1,0,0),pi,'cafe','The Clay Oven'); fx(b,'tray',(1.30,.62,.89),0.,'The Clay Oven')
        PL=[(-17.4,13.),(-17.4,20.),(-3.,13.),(-3.,20.)]; [b.rod((x,y,z),(x,y,z+3.6),.05,STEEL,8) for x,y in PL]; [b.col((x,y,z+1.8),(.12,.12,3.6)) for x,y in PL]; [hang(b,q,(*p_,z+3.5),(*r_,z+3.5),(13,5)[q],.5) for p_,r_ in((PL[0],PL[2]),(PL[1],PL[3]),(PL[0],PL[3]),(PL[1],PL[2]))]
    # lines from wing to wing with somebody's washing: two storeys up
    if q<2:
        for i,(y,h) in enumerate(((-9.,9.4),(-2.,8.9),(7.,9.6),(24.6,9.2))):
            u=np.linspace(0,1,(25,9)[q]); L_=np.column_stack([-21.2+42.4*u,np.full(len(u),y),h-1.1*4*u*(1-u)]); b.rods(L_[:-1],L_[1:],.008,DK,4); g=np.random.default_rng(i+20)
            for j in range(13):
                uu=.10+.06*j+.012*g.random(); 
                if g.random()<.25 or .44<uu<.50: continue
                x=-21.2+42.4*uu; zz=h-1.1*4*uu*(1-uu); k=int(g.integers(4)); m=(CLO+QLT)[int(g.integers(16))]
                if k==0 or q: w_=g.uniform(1.,1.7); S_=np.array([[(x+w_*a_,y+.06*math.sin(a_*8+j)*c_,zz-1.5*c_) for c_ in(0,.33,.66,1)] for a_ in np.linspace(0,1,6)]); b.sheet(S_,m,None,True,fix=1); b.sheet(S_,m,None,True,flip=True,fix=1)
                else: garm(b,(x+.3,y,zz),pi/2,(k+1)%4,m,1.1)
    # somebody's bicycle workshop, chess of stone, compost, beds of herbs at the door
    for i,(x,y) in enumerate(((3.4,13.2),(5.4,13.2))): b.lathe([(.30,0),(.24,.06),(.10,.14),(.10,.64),(.44,.70),(.46,.74),(0,.74)],STO,(20,10,6)[q],(x,y,z),sharp=False); b.col((x,y,.38),(.8,.8,.76)); [(b.lathe([(.22,0),(.16,.10),(.16,.34),(.22,.45),(0,.45)],STO,(16,8,6)[q],(x,y+s*.85,z)),b.col((x,y+s*.85,.22),(.4,.4,.45)),q==0 and fx(b,'seat',(x,y+s*.85,z+.47),-s*pi/2)) for s in(1,-1)]; q==0 and ([b.boxes([(x-.245+.07*c_,y-.245+.07*r_,z+.744)],[(.07,.07,.004)],[CER,DK][(c_+r_)%2]) for c_ in range(8) for r_ in range(8)],[b.lathe([(.022,0),(.016,.02),(.009,.05),(.015,.065),(0,.08)],[LIN,WDK][s],9,(x-.245+.07*((k*5+i)%8),y-.245+.07*([6,7,5,4][k%4] if s else [1,0,2,3][k%4]),z+.746)) for s in(0,1) for k in range(7)])
    for s in(1,-1): bed(b,q,rect(3.,1.4,(s*6.4,-15.6)),z,.45,'MEGA_a9694c_.82_0_b',LW); q<2 and [leafs(b,(s*6.4-1.2+.35*i,-15.6+.3*(i%3-1),z+.5),.34,i+(s>0)*7) for i in range(8)]
    # the gate to the street: two lamps, the name of the house, letters as tall as a hand
    for s in(1,-1): b.boxes([(s*9.,38.,z+1.1)],[(.9,.9,2.2)],BRK,bev=.02 if q==0 else 0); b.boxes([(s*9.,38.,z+2.26)],[(1.1,1.1,.14)],CC); b.col((s*9.,38.,1.1),(.9,.9,2.2)); q<2 and lampion(b,q,(s*9.,38.,z+2.66),.01,r=.22)
    q<2 and (b.rods([(-9.,38.,z+4.1)],[(9.,38.,z+4.1)],.05,STEEL,8),b.rods([(s*9.,38.,z+2.3) for s in(1,-1)],[(s*9.,38.,z+4.1) for s in(1,-1)],.05,STEEL,8)); [label(b,q,(0,38.+s*.06,z+4.5),s*pi/2,'SWALLOW COURT',5.,.7,DK) for s in(1,-1)]
    for i,(x,y,k,s) in enumerate(((-34.,40.,0,1.25),(-22.,41.,1,1.1),(22.,41.,2,1.1),(34.,40.,0,1.25),(-19.6,29.,1,1.),(19.,28.6,2,1.),(1.6,24.,1,1.1),(16.8,-9.,2,.9),(-18.4,-11.6,0,.9))): tree(x,y,z,k,s); b.col((x,y,1.2),(.4,.4,2.4)); q<2 and ring(b,ngon((20,8)[q],.35,(x,y)),ngon((20,8)[q],1.,(x,y)),z+.03,SOIL)
    [bench(b,x,y,z,a) for x,y,a in((1.2,4.,0.),(8.6,10.6,-pi/2),(18.,9.,pi),(-3.6,27.,pi/2),(4.,27.,pi/2))]; [lamp(b,q,x,y,z,a) for x,y,a in((-19.4,-4.,0.),(19.4,14.,pi),(-19.4,25.,0.),(0.6,-10.,0.),(2.,30.,0.),(-12.,44.,0.),(12.,44.,pi))]
    if q==0:
        fx(b,'drop',(8.6,2.4,z+.2),0.) if False else None; fx(b,'use',(3.,1.6,z),0.,'pond'); [npc(b,(x,y,z),a,r_) for x,y,a,r_ in((4.,-2.2,.5,'look'),(-7.,1.4,pi*1.2,'child'),(10.2,15.,pi/2,'child'),(13.6,15.2,2.,'child'),(-15.4,20.6,pi*.8,'fix'),(3.4,10.4,1.2,'look'))]; [bulb(b,(x,y,z+3.2)) for x,y in((-10,16),(9,-4),(11,18),(0,34))]
        fx(b,'use',(0.,36.4,z),pi/2,'plaque','swallow')
def swing_(b,q): # origin: where the ropes are tied
    b.rods([(s*.24,0,0) for s in(1,-1)],[(s*.24,0,-2.12) for s in(1,-1)],.010,'PLAIN_cbb894_.95',(6,5,4)[q]); b.boxes([(0,0,-2.14)],[(.58,.22,.035)],OAK,bev=.008 if q==0 else 0); q==0 and (b.lathe([(.020,-.03),(.026,0),(.020,.03)],'PLAIN_cbb894_.95',8,(.24,0,-2.10)),b.lathe([(.020,-.03),(.026,0),(.020,.03)],'PLAIN_cbb894_.95',8,(-.24,0,-2.10)))
def gbar(b,q): # a bar with its plates
    b.rod((-1.1,0,0),(1.1,0,0),.014,STL,(10,6,4)[q],cap=True); [b.rod((s*(.80+.05*j),0,0),(s*(.80+.05*(j+1)-.006),0,0),.225-.03*j,[DK,HU[0],HU[5]][j],(30,14,8)[q],cap=True) for s in(1,-1) for j in range(3)]; q==0 and [b.rod((s*.775,0,0),(s*.80,0,0),.03,STEEL,12,cap=True) for s in(1,-1)]
def glowball(b,q): b.lathe([(math.cos(u),.86*math.sin(u)) for u in np.linspace(-1.35,1.35,(13,7,5)[q])],'EMIT_ffe0b0_2.2',(24,12,8)[q],(0,0,0),sharp=False)
def curtain(b,q): # one metre wide, one high, in folds; both sides
    n=(33,13,5)[q]; u=np.linspace(0,1,n); S_=np.array([[(a_,.05*math.sin(a_*26)*(1-.35*v)+.012*math.sin(a_*61+2),v) for v in(0,.5,1)] for a_ in u]); b.sheet(S_,'PLAIN_d8c9a8_.95',None,True,fix=1); b.sheet(S_,'PLAIN_d8c9a8_.95',None,True,flip=True,fix=1)
def houseplant(b,q): # the little tree that one has to water
    g=np.random.default_rng(4); P=[A(0,0,0),A(.02,.01,.25),A(-.01,.03,.50),A(.03,.0,.78),A(.02,.02,1.02)]; [b.rod(P[i],P[i+1],.020-.003*i,WDK,(8,5,4)[q],r2=.017-.003*i) for i in range(4)]; B=[]
    for i in range(7): a_=i*2.4; h_=.38+.10*i; o=A(0.01,.02,h_); e=o+A(.24*math.cos(a_),.24*math.sin(a_),.16); b.rod(o,e,.008,WDK,5,r2=.005); B+=[e,(o+e)/2+A(0,0,.03)]
    for i,p in enumerate(B+[P[4],P[4]+A(0,0,.08)]): leafs(b,tuple(p),.26+.06*(i%3),i)
def sock(b,q): # somebody's
    K=['PLAIN_c2483a_.95','PLAIN_f0e6d0_.95','PLAIN_3f6f8a_.95']; [b.boxes([(-.02+.034*i,0,.018)],[(.033,.085-.002*i,.026)],K[i%3],bev=.010 if q==0 else 0) for i in range(6)]; [b.boxes([(-.045-.004*abs(i-1),.055+.034*i,.018)],[(.085,.033,.026)],K[(i+1)%3],bev=.010 if q==0 else 0) for i in range(4)]
def find(k): # things one brings home, as they stand on a shelf
    def f(b,q):
        if k==0: [b.boxes([(0,0,.02+.036*i)],[(.20-.01*i,.27-.02*i,.032)],CLO[(i*3+1)%10],bev=.004,R=[Rz(.18*math.sin(i*2.3))]) for i in range(4)]; q==0 and [b.boxes([(.006,0,.02+.036*i)],[(.20-.01*i,.255-.02*i,.022)],LIN,R=[Rz(.18*math.sin(i*2.3))]) for i in range(4)]
        elif k==1: b.lathe([(.055,0),(.060,.012),(.060,.17),(.045,.21),(.018,.235),(.018,.285),(.023,.288),(.023,.30),(0,.30)],'PLAIN_2f5a44_.08_.1',(22,10,6)[q],sharp=False); b.boxes([(.0602,0,.10)],[(.002,.06,.08)],LIN); b.lathe([(.016,.298),(.016,.325),(0,.325)],WLT,10)
        elif k==2: b.lathe([(.06,0),(.085,.11),(.09,.115),(.08,.115),(0,.10)],CLAY[1],(20,10,6)[q]); [leafs(b,(.03*math.cos(i*2.1),.03*math.sin(i*2.1),.14+.05*i),.20,i) for i in range((4,3,2)[q])]
        elif k==3: ship_(b,(0,0,0),45,1.) if q<2 else b.boxes([(0,0,.2)],[(.06,.34,.06)],W)
        elif k==4: b.lathe([(.05,0),(.05,.012),(0,.02)],WDK,14); g=np.random.default_rng(3); [b.lathe([(.022+.01*(i%3),0),(.026+.01*(i%3),.06+.02*(i%4)),(0,.10+.03*(i%4))],['PLAIN_8fd0d8_.06_.1','PLAIN_b9a8e0_.06_.1'][i%2],6,(.035*math.cos(i*1.3)*(i>0),.035*math.sin(i*1.3)*(i>0),.015),R=Rz(i)@Rx(.5*math.sin(i*1.3)*(i>0))@Ry(.5*math.cos(i*1.3)*(i>0))) for i in range((7,5,3)[q])]
        elif k==5: b.boxes([(0,0,.012)],[(.15,.15,.024)],WDK); b.lathe([(.055,.024),(.085,.07),(.085,.17),(.055,.215)],'EMIT_ffd9a0_1.1',(18,10,6)[q],sharp=False); q==0 and [b.lathe([(.0875,.06+.03*i),(.0895,.063+.03*i),(.0875,.066+.03*i)],WDK,18) for i in range(4)]; b.boxes([(0,0,.222)],[(.11,.11,.015)],WDK)
        elif k==6: b.lathe([(.06,0),(.064,.005),(.064,.13),(.06,.135),(0,.135)],'PLAIN_c98b3a_.3_.5',(22,10,6)[q]); b.lathe([(.0665,.105),(.0665,.14),(0,.145)],BRS,(22,10,6)[q]); b.boxes([(.0645,0,.06)],[(.002,.07,.05)],LIN)
        elif k==7: [b.boxes([(0,0,.02+.034*i)],[(.28,.24,.033)],QLT[(i*2+1)%6],bev=.012 if q==0 else 0,R=[Rz(.05*(i%2*2-1))]) for i in range(4)]
        elif k==8: # an animal out of one piece of wood, on wheels
            b.boxes([(0,0,.125)],[(.19,.09,.10)],OAK,bev=.03); b.boxes([(.12,0,.175)],[(.09,.07,.075)],OAK,bev=.025); [b.boxes([(.115,s*.03,.222)],[(.012,.022,.03)],WDK,bev=.005) for s in(1,-1)]; b.boxes([(.168,0,.165)],[(.02,.026,.02)],BLK,bev=.006); [b.rod((sx*.07,sy*.05,.045),(sx*.07,sy*.072,.045),.042,RSE,(18,10,6)[q],cap=True) for sx in(1,-1) for sy in(1,-1)]; b.rod((-.095,0,.14),(-.14,0,.18),.007,WDK,6)
        elif k==9: b.lathe([(.05,0),(.055,.01),(.13,.075),(.135,.08),(.125,.078),(.045,.02),(0,.018)],TEA,(26,12,8)[q],sharp=False); [b.lathe([(.037*math.cos(u),.037*math.sin(u)+.037) for u in np.linspace(-1.5,1.5,6)],['PLAIN_d99a2f_.5','PLAIN_b5433a_.5','PLAIN_7fa03a_.5'][i%3],(12,8,5)[q],(.055*math.cos(i*1.26)*(i>0),.055*math.sin(i*1.26)*(i>0),.030+.03*(i==0)),sharp=False) for i in range(6)]
        elif k==10: b.boxes([(0,0,.13)],[(.018,.30,.24)],OAK,bev=.005,R=[Ry(-.16)]); b.boxes([(.0115,0,.13)],[(.003,.26,.20)],LIN,R=[Ry(-.16)]); [b.disc((.0145,-.05+.06*i,.11+.03*(i%2)),.035,HU[i*2],14,Ry(pi/2-.16)) for i in range(3)]; b.boxes([(-.045,0,.07)],[(.012,.04,.15)],OAK,R=[Ry(.5)])
        else: b.boxes([(0,0,.06)],[(.13,.19,.11)],WDK,bev=.008); b.boxes([(0,0,.119)],[(.11,.17,.01)],BRS,bev=.002); b.lathe([(.022,0),(.030,.01),(.030,.03),(.022,.04),(0,.04)],BRS,16,(0,-.04,.123)); q==0 and [b.boxes([(.01*(i%2),.01+.011*i,.128)],[(.06,.007,.004)],STL) for i in range(6)]; b.rod((.0,.095,.07),(.0,.125,.07),.005,STL,6); b.rod((.0,.125,.07),(.0,.125,.11),.005,STL,6)
    return f
def heron(b,q): # the bird of the pond: origin between its feet, looks along +x
    N=(18,9,5)[q]; G='PLAIN_9fb0ba_.8'; D_='PLAIN_39444c_.8'; u=np.linspace(0,1,N); S_=[]
    def tube_(C,R1,R2,m): # a body along a line, with two radii
        C=np.asarray(C,float); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; Y=np.tile(A(0,1,0),(len(C),1)); X=np.cross(Y,T); v=np.linspace(0,2*pi,(13,8,6)[q]); b.sheet(np.array([[C[i]+Y[i]*R1[i]*math.cos(w)+X[i]*R2[i]*math.sin(w) for w in v] for i in range(len(C))]),m,None,True,away=tuple(C.mean(0)))
    tube_([(-.34+.62*t_,0,.66+.13*t_-.05*math.sin(t_*pi)) for t_ in u],.115*np.sin(np.clip(u*.96+.04,0,1)*pi)**.6+.004,.125*np.sin(np.clip(u*.96+.04,0,1)*pi)**.7+.004,G); n_=[(.24,0,.78),(.34,0,.86),(.37,0,.96),(.32,0,1.05),(.30,0,1.14),(.34,0,1.22),(.42,0,1.25)]; n_=np.array(n_); tt=np.linspace(0,1,(19,9,5)[q]); C=np.stack([np.interp(tt,np.linspace(0,1,7),n_[:,i]) for i in range(3)],1); tube_(C,np.interp(tt,(0,.2,.8,.92,1),(.055,.034,.026,.040,.012)),np.interp(tt,(0,.2,.8,.92,1),(.06,.036,.026,.036,.012)),'PLAIN_e6e8e6_.8'); tube_([(.42,0,1.25),(.50,0,1.243),(.60,0,1.23)],[.014,.010,.002],[.016,.010,.002],'PLAIN_d9a23a_.4')
    b.boxes([(.35,s*.022,1.275) for s in(1,-1)],[(.12,.016,.018)],BLK); b.rods([(.27,s*.01,1.265) for s in(1,-1)],[(.12,s*.03,1.19) for s in(1,-1)],.005,BLK,4); [b.boxes([(-.06,s*.115,.71)],[(.52,.025,.15)],D_,bev=.012 if q==0 else 0,R=[Ry(.16)]) for s in(1,-1)]; b.boxes([(-.38,0,.60)],[(.18,.10,.02)],D_,R=[Ry(.5)])
    b.rods([(.0,s*.045,.58) for s in(1,-1)]+[(.02,.045,.31),(-.02,-.045,.31)],[(.02,.045,.31),(-.02,-.045,.31),(0,.045,.02),(0,-.045,.02)],.010,'PLAIN_8a7a3a_.6',6); q==0 and b.rods([(0,s*.045,.015) for s in(1,-1) for _ in range(3)]+[(0,s*.045,.015) for s in(1,-1)],[(.10*math.cos(a_),s*.045+.10*math.sin(a_),.006) for s in(1,-1) for a_ in(-.5,0,.5)]+[(-.07,s*.045,.006) for s in(1,-1)],.005,'PLAIN_8a7a3a_.6',5)
def martin(b,q): # a swallow with its wings spread: looks along +x
    BK_='PLAIN_1f2a44_.35'; WB='PLAIN_efe6da_.8'; u=np.linspace(0,1,(11,6,4)[q]); v=np.linspace(0,2*pi,(11,7,5)[q]); r=.020*np.sin(np.clip(u*.94+.05,0,1)*pi)**.75+.0008; S_=np.array([[(-.075+.15*u[i],r[i]*math.cos(w),r[i]*.95*math.sin(w)) for w in v] for i in range(len(u))]); h=len(v)//2; b.sheet(S_,BK_,None,True,away=(0,0,0)); b.lathe([(.0185*math.sin(w),-.055*math.cos(w)) for w in np.linspace(.2,2.9,6)],WB,(10,6,4)[q],(.0,0,-.0035),R=Ry(pi/2),sharp=False); b.boxes([(.062,0,-.006)],[(.018,.016,.010)],'PLAIN_9a3f2a_.8')
    for s in(1,-1): W_=A((.040,s*.012,.006),(.030,s*.085,.018),(-.010,s*.165,.010),(-.040,s*.175,.006),(-.018,s*.085,.010),(-.030,s*.012,.004)); F_=[[0,1,4],[0,4,5],[1,2,4],[2,3,4]]; [b.add(W_,F_ if d else [f[::-1] for f in F_],np.zeros((6,2)),BK_ if (d==(s>0)) else 'PLAIN_6d6a6a_.8') for d in(True,False)]; T_=A((-.065,s*.002,.0),(-.070,s*.012,.0),(-.155,s*.040,.0)); [b.add(T_,f,np.zeros((3,2)),BK_) for f in([[0,1,2]],[[2,1,0]])]
house('homes',shell,'HMT','HM',{
 'a':((-6,62,7),(0,-8,10),20,'x'),'b':((0,33,1.7),(-2,-18,8),20,'x'),'c':((19,-12,7.5),(-14,20,2),20,'x'),'d':((46,70,30),(0,-14,18),24,'x'),'e':((13,-22.4,1.7),(-14,-32,1.7),20,0),
 'f':((-25.6,28.,1.7),(-36,2,1.3),20,0),'g':((-26,-6.,1.9),(-35,-28,1.2),20,0),'h':((25.5,27.6,1.7),(36,4,1.3),20,0),'i':((25.6,-5.4,1.7),(36,-30,1.3),20,0),
 'j':((25.,17.4,7.55),(37,28.6,7.1),19,0),'k':((38.9,28.8,7.5),(27.5,12,7.9),19,0),'l':((33.2,13.6,10.2),(31.,9.6,8.8),20,0),'m':((25.,8.6,7.5),(38,-10,6.8),19,0),'n':((-25.2,16.,7.5),(-38,27,7.3),19,0),'o':((-25.,8.,7.5),(-37,-10,6.6),19,0),'p':((-25.,-19.2,7.5),(-37,-32,6.8),19,0),
 'q':((-25.,8.,13.3),(-37,27,12.6),19,0),'r':((25.2,28.6,13.9),(33.6,-4,14.),20,0),'s':((-25.,-33,19.1),(-36,10,18),20,'x'),'t':((25.,-32.,19.1),(33,14,18.4),20,'x'),'u':((-16,-21.4,19.1),(6,-34,18.8),20,0),'v':((6.6,-21.,7.5),(-8,-32,7.2),20,0),'w':((21.9,26,7.5),(22.6,-10,7.2),20,'x'),'x':((25.,-15.,7.5),(36,-32,6.8),19,0)},'hm',extra=(('HERON',heron),('SWFT',martin),('SWNG',swing_),('GBAR',gbar),('GLOW',glowball),('CURT',curtain),('PLNT',houseplant),('SOCK',sock),*[(f'FND{k}',find(k)) for k in range(12)]))
