"""HALCYON PLATFORM on Serenara: landing deck, laboratory, a shaft down to a room of glass in the sea, floating dock, crane, buoys.
z = 0 is the quiet sea, y north (the door over the sea), x east.   python seradeck.py [noexp] [shot VIEW ...]"""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fieldkit import *
import fieldkit; K_=fieldkit.K_
CR='paint#e6dfcd'; CR2='paint#cfc7b2'; ORN='paint#d9702a'; NVB='paint#27405a'; LG='paint#b9b3a2'; WET='drowned#6b6a52'; TID='rustmetal#9c8f7a'; IN='paint#efeae0'; FL='tread#7d8488'; WD='wood#a8794e'; DKW='planks#9a7b58'; GRA='grate'; CLO='cloth#3f6470'; CLO2='cloth#c9a06a'; GLA='GLASS_clear'; GLV='GLASS_visor'; WRM='EMIT_ffd8a0_5'; CYA='EMIT_7fe8ff_6'; REDL='EMIT_ff3a22_8'; GRNL='EMIT_4dff8a_8'
TOP=15.2; R0=15.5; LAB=12.4; OX,OY=21.5,-5.5; OZ=-11.2; OR=4.3; r=random.Random(4)
ALLP=[]
class PN(Part):
    """at(...) holds until the next at(): no blocks"""
    def at(s,x=0,y=0,z=0,rx=0,ry=0,rz=0,sc=1):
        s.stack[:]=[M.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4()@M.Scale(sc,4)]
def P0(n,o=(0,0,0),parent=None): q=PN(n,origin=o); ALLP.append(q); return q
def ann(p,c,ra,rb,z,m,n=72,k=4,up=True,tile=None):
    """a flat ring (or disc) seen from above, or from below"""
    a=len(p.bm.faces); p.grid(lambda u,v:(c[0]+(ra+(rb-ra)*u)*cos(2*pi*v),c[1]+(ra+(rb-ra)*u)*sin(2*pi*v),z),k,n+1,m,smooth=False,flip=not up,tile=tile); p.bm.faces.ensure_lookup_table(); L=p.bm.faces.layers.int.get('fix')
    for i in range(a,len(p.bm.faces)): p.bm.faces[i][L]=1
def octo(R,a0=pi/8,n=8): return [(R*cos(a0+2*pi*i/n)/cos(pi/n),R*sin(a0+2*pi*i/n)/cos(pi/n)) for i in range(n)]
def rail(p,pts,z,closed=False,h=1.1,gap=(),kick=True,step=1.35,col=CR):
    """posts, hand rail, two knee rails, toe board; gap: (index of the stretch, from, to) stays open"""
    n=len(pts); E=[(pts[i],pts[(i+1)%n],i) for i in range(n if closed else n-1)]
    for (a,b,i) in E:
        L=hypot(b[0]-a[0],b[1]-a[1]); u=((b[0]-a[0])/L,(b[1]-a[1])/L); G=[g for g in gap if g[0]==i]; cuts=[(0,L)]
        for _,g0,g1 in G: cuts=[c for s,e in cuts for c in ((s,min(e,g0)),(max(s,g1),e)) if c[1]-c[0]>.05]
        za=a[2] if len(a)>2 else z; zb=b[2] if len(b)>2 else z; H=lambda t:za+(zb-za)*t/L
        for s,e in cuts:
            q=lambda t,k,o=0:(a[0]+u[0]*t-u[1]*o,a[1]+u[1]*t+u[0]*o,H(t)+k); m=max(1,round((e-s)/step))
            p.tube([q(s,h),q(e,h)],.024,col,10); [p.tube([q(s,k),q(e,k)],.0135,ST,8) for k in(.40,.75)]
            for k in range(m+1): t=s+(e-s)*k/m; t=min(max(t,s+.02),e-.02); p.tube([q(t,-.02),q(t,h)],.019,col,8); p.box(q(t,.006),(.09,.09,.012),DM,.002,rot=(0,0,atan2(u[1],u[0]))); [bolt(p,(q(t,.016)[0]+dx,q(t,.016)[1]+dy,q(t,.016)[2]),.006) for dx,dy in((.03,.03),(-.03,-.03))]
            c=q((s+e)/2,h/2); sl=atan2(zb-za,L)
            if kick: p.box(q((s+e)/2,.075,.03),(hypot(e-s,(e-s)*(zb-za)/L),.008,.12),ORN if i%2==0 else CR,.002,rot=(0,-sl,atan2(u[1],u[0])))
            p.colbox((c[0],c[1],c[2]),(e-s,.06,h+.05+abs(zb-za)*(e-s)/L*0),(0,-sl,atan2(u[1],u[0])))
def ladder(p,x,y,z0,z1,face=(0,-1),cage=True,w=.44):
    f=face; s=(-f[1],f[0]); q=lambda a,b,z:(x+s[0]*a+f[0]*b,y+s[1]*a+f[1]*b,z)
    for k in(-1,1): p.tube([q(k*w/2,.16,z0),q(k*w/2,.16,z1),q(k*w/2,.10,z1+.85),q(k*w/2,-.35,z1+1.0)],.021,ORN,10,smoothn=3); [p.tube([q(k*w/2,.16,z),q(k*w/2,0,z)],.012,ST,6) for z in [z0+.4+i*2.2 for i in range(int((z1-z0)/2.2)+1)]]
    for i in range(int((z1-z0)/.29)): z=z0+.15+i*.29; p.tube([q(-w/2,.16,z),q(w/2,.16,z)],.013,ST,8)
    if cage:
        for i in range(max(0,int((z1-z0-2.2)/1.0)+1)): z=z0+2.3+i*1.0; p.tube([q(.36*cos(a),.16+.02+.62*max(0,sin(a))*1.05,z) for a in [pi*j/10 for j in range(11)]],.010,ORN,6)
        for a in(.25*pi,.5*pi,.75*pi): p.tube([q(.36*cos(a),.18+.65*sin(a),z0+2.3),q(.36*cos(a),.18+.65*sin(a),z1+.6)],.008,ORN,6)
def leg(p,x,y,R,z1,z0=-26):
    """a tube that goes into the reef: paint above, a rusty belt where the tide goes, growth below"""
    p.lathe([(R,3.4),(R,z1-.8),(R*1.35,z1-.25),(R*1.35,z1)],LG,40,c=(x,y,0),cap=False); p.lathe([(R*1.004,-.9),(R*1.012,.4),(R*1.008,2.2),(R*1.002,3.4)],TID,40,c=(x,y,0),cap=False)
    def f(u,v):
        a=2*pi*u; z=z0+(-.9-z0)*v; k=1+.030*sin(a*3+z*1.7)+.022*sin(a*7-z*3.1)+.018*sin(a*13+z*6.3); return (x+R*k*cos(a),y+R*k*sin(a),z)
    p.grid(f,48,64,WET,closed_u=False,tile=3); [p.torus((x,y,z),R*1.02,.05,DM,40,8) for z in(3.4,7.2,11.)]
    for i in range(16): a=2*pi*i/16; [bolt(p,(x+(R*1.02+.05)*cos(a),y+(R*1.02+.05)*sin(a),z),.022) for z in(3.4,7.2,11.)]
    for k in range(3): a=2*pi*k/3+.4; p.box((x+(R+.14)*cos(a),y+(R+.14)*sin(a),-6.),(.16,.16,1.5),'PLAIN_9a9c98_.6_.5',.03,rot=(0,0,a)) # zinc
    p.colbox((x,y,(z1+z0)/2),(R*1.75,R*1.75,z1-z0),(0,0,pi/8)); p.colbox((x,y,(z1+z0)/2),(R*1.75,R*1.75,z1-z0),(0,0,pi/8+pi/4))
def brace(p,a,b,R,m=LG):
    lo=min(a[2],b[2]); hi=max(a[2],b[2]); L=[a,b]
    if lo<-.5<hi: t=(-.5-a[2])/(b[2]-a[2]); c=tuple(a[i]+(b[i]-a[i])*t for i in range(3)); p.tube([a,c],R,m if a[2]>b[2] else WET,16); p.tube([c,b],R,WET if a[2]>b[2] else m,16)
    else: p.tube(L,R,WET if hi<0 else m,16)
    for e,o in((a,b),(b,a)): d=[(o[i]-e[i]) for i in range(3)]; l=sqrt(sum(q*q for q in d)); s=1.15/l; p.tube([tuple(e[i]+d[i]*s*k for i in range(3)) for k in(.72,1.0)],R*1.35,DM if hi>0 else WET,16)
def lamp_(p,c,m=WRM,w=.34): p.box((c[0],c[1],c[2]+.05),(w+.06,.16,.07),DM,.02,2); p.box((c[0],c[1],c[2]),(w,.10,.045),m,.015,2)
def lifering(p,c,ry=0): 
    p.torus(c,.30,.065,'PLAIN_e8572a_.55_0',36,14,'y'); [p.torus((c[0]+.30*cos(a),c[1],c[2]+.30*sin(a)),.069,.012,WH,14,6,'z' if abs(sin(a))<.5 else 'x') for a in(0,pi/2,pi,3*pi/2)]
def stair(p,a,b,w,m=GRA,gapside=None):
    """open steps of grating between two stringers from a (top) to b (foot); hand rails on both sides"""
    dx,dy=b[0]-a[0],b[1]-a[1]; L=hypot(dx,dy); H=a[2]-b[2]; n=max(2,round(H/.186)); u=(dx/L,dy/L); s=(-u[1],u[0]); an=atan2(u[1],u[0]); sl=atan2(H,L)
    for k in(-1,1): p.box((a[0]+dx/2+s[0]*k*(w/2+.03),a[1]+dy/2+s[1]*k*(w/2+.03),(a[2]+b[2])/2-.10),(hypot(L,H)+.2,.05,.26),CR2,.008,rot=(0,sl,an))
    for i in range(1,n): t=(i-.0)/n; z=a[2]-H*i/n; c=(a[0]+dx*(t-.5/n),a[1]+dy*(t-.5/n),z); p.box((c[0],c[1],z-.018),(L/n+.03,w,.036),m,.0,rot=(0,0,an)); p.box((c[0]+u[0]*(L/n/2+.005),c[1]+u[1]*(L/n/2+.005),z-.016),(.028,w,.042),ORN,.004,rot=(0,0,an))
    for k in(-1,1): rail(p,[(a[0]+s[0]*k*(w/2+.03),a[1]+s[1]*k*(w/2+.03),a[2]+.02),(b[0]+s[0]*k*(w/2+.03),b[1]+s[1]*k*(w/2+.03),b[2]+.02)],0,kick=False,step=1.6)
    p.colbox((a[0]+dx/2-0,a[1]+dy/2,(a[2]+b[2])/2-.13),(hypot(L,H)+.10,w+.1,.24),(0,sl,an))
def slab(p,pts,z,t,m,under=CR2,edge=ORN): p.poly(pts,m,t,bev=.0) if False else None
# ------------------------------------------------------------------ the landing deck
def deck():
    p=P0('D_deck'); O=octo(R0); I=octo(R0-.35)
    Rm=R0-.30; hw=lambda y:Rm*1.0824 if False else (Rm if abs(y)<Rm*.4142 else Rm-(abs(y)-Rm*.4142)); ny=26; ys=sorted(set([-Rm+2*Rm*i/ny for i in range(ny+1)]+[Rm*.4142,-Rm*.4142]))
    for za,m,up in((TOP,'hull#7f868b',True),(TOP-.10,CR2,False)):
        for a,b in zip(ys,ys[1:]):
            p.grid(lambda u,v:((2*u-1)*hw(a+(b-a)*v),a+(b-a)*v,za),25,2,m,smooth=False,tile=3.2,flip=not up)
    # the edge: a box girder all round with stiffeners, below it a second one, between them a web
    for i in range(8):
        a,b=O[i],O[(i+1)%8]; L=hypot(b[0]-a[0],b[1]-a[1]); an=atan2(b[1]-a[1],b[0]-a[0]); c=((a[0]+b[0])/2,(a[1]+b[1])/2); n=(sin(an),-cos(an))
        p.box((c[0]-n[0]*.15,c[1]-n[1]*.15,TOP-.16),(L+.12,.34,.30),CR,.02,2,rot=(0,0,an)); p.box((c[0]+n[0]*.025,c[1]+n[1]*.025,TOP-.16),(L*.94,.012,.13),ORN,.0,rot=(0,0,an)); p.box((c[0]-n[0]*.55,c[1]-n[1]*.55,TOP-1.55),(L*.93,.24,.24),CR2,.015,rot=(0,0,an))
        m=9
        for k in range(m): t0,t1=(k)/m,(k+1)/m; A=lambda t,o,z:(a[0]+(b[0]-a[0])*(.04+.92*t)-n[0]*o,a[1]+(b[1]-a[1])*(.04+.92*t)-n[1]*o,z); p.tube([A(t0,.35,TOP-.3),A((t0+t1)/2,.55,TOP-1.45),A(t1,.35,TOP-.3)],.042,LG,8); p.box(A((t0+t1)/2,.02,TOP-.16),(.03,.06,.28),CR2,.004,rot=(0,0,an))
        # the net one falls into
        q=lambda t,o,z:(a[0]+(b[0]-a[0])*t+n[0]*o,a[1]+(b[1]-a[1])*t+n[1]*o,z)
        if i not in(5,7):
            for k in range(8): t=.03+.94*k/7; p.tube([q(t,.02,TOP-.28),q(t,1.45,TOP-.02)],.022,ST,8)
            p.tube([q(.03,1.45,TOP-.02),q(.97,1.45,TOP-.02)],.022,ST,8)
            for k in range(1,15): w=k/15; p.tube([q(.03,1.45*w,TOP-.28+.26*w-.05*sin(pi*w)),q(.97,1.45*w,TOP-.28+.26*w-.05*sin(pi*w))],.0045,'PLAIN_c8c2ae_.8_0',4)
            for k in range(1,60): t=.03+.94*k/60; p.tube([q(t,0,TOP-.28),q(t,.72,TOP-.20),q(t,1.45,TOP-.02)],.0035,'PLAIN_c8c2ae_.8_0',4)
    # beams under the plate
    for k in range(-6,7): y=k*2.3; h=min(R0-.6,(R0/cos(pi/8))-abs(y)*.62) if abs(y)<R0-.8 else 0; h=R0-.6 if abs(y)<6.2 else R0-.6-(abs(y)-6.2)*1.0; h>1 and p.box((0,y,TOP-.36),(2*h,.10,.46),CR2,.0); h>1 and p.box((0,y,TOP-.60),(2*h,.24,.03),CR2,.0)
    for x in(-10.5,0,10.5): p.box((x,0,TOP-.95),(.34,26.5,.62),CR2,.012); p.box((x,0,TOP-1.27),(.50,26.5,.04),CR2,.0)
    for y in(-10.5,10.5): p.box((0,y,TOP-.95),(26.5,.34,.62),CR2,.012)
    # pipes and trays that run beneath
    for k,(m,rr) in enumerate(((ORN,.07),(NVB,.09),(ST,.05),(ST,.05),(LG,.12))): p.tube([(-12.5,2.6+k*.32,TOP-1.55),(12.8,2.6+k*.32,TOP-1.55),(14.6,2.6+k*.32,TOP-2.6)],rr,m,10,smoothn=2)
    # markings, grips, lights, cleats for the pod's feet
    for R,w,m in((9.6,.30,WH),(6.1,.16,'PLAIN_e0902c_.6_0')):
        p.grid(lambda u,v:((R+w*(v-.5))*cos(2*pi*u),(R+w*(v-.5))*sin(2*pi*u),TOP+.006),97,2,m,smooth=False)
    for s in(-1,1): p.box((s*1.35,0,TOP+.006),(.42,3.9,.004),WH,0)
    p.box((0,0,TOP+.006),(2.4,.42,.004),WH,0)
    for i in range(24):
        a=2*pi*i/24+pi/24; x,y=11.9*cos(a),11.9*sin(a); p.lathe([(0,0),(.15,0),(.14,.030),(.09,.045),(0,.045)],DM,20,c=(x,y,TOP)); p.lathe([(0,.044),(.065,.044),(.055,.062),(0,.066)],CYA if i%3 else WRM,16,c=(x,y,TOP))
    for i in range(36): a=2*pi*i/36; p.box((7.9*cos(a),7.9*sin(a),TOP+.006),(.9,.09,.004),'PLAIN_dcd6c6_.7_0',0,rot=(0,0,a))
    for k in range(-5,6): # anti-slip strips and drains
        for s in(-1,1): p.box((s*13.2,k*1.1,TOP+.004),(1.6,.05,.006),BK,0); p.box((k*1.1,s*13.2,TOP+.004),(.05,1.6,.006),BK,0)
    for a in(pi/4,3*pi/4,5*pi/4,7*pi/4): x,y=12.7*cos(a),12.7*sin(a); p.box((x,y,TOP+.006),(1.0,.30,.012),GRA,0,rot=(0,0,a)); 
    # rail with the ways out: east (i 7..0) to the laboratory, south to the dock stairs
    rail(p,I,TOP,True,gap=((7,5.35,7.05),(5,3.0,4.6)))
    p.colbox((0,0,TOP-.2),(2*R0,2*R0*.414,.4)); p.colbox((0,0,TOP-.2),(2*R0*.414,2*R0,.4)); p.colbox((0,0,TOP-.2),(2*R0,2*R0*.414,.4),(0,0,pi/4)); p.colbox((0,0,TOP-.2),(2*R0*.414,2*R0,.4),(0,0,pi/4))
    for x in(-10.5,10.5):
        for y in(-10.5,10.5): leg(p,x,y,.95,TOP-1.3)
    for a,b in(((-10.5,-10.5),(10.5,-10.5)),((10.5,-10.5),(10.5,10.5)),((10.5,10.5),(-10.5,10.5)),((-10.5,10.5),(-10.5,-10.5))):
        if not(a[1]<0 and b[1]<0): brace(p,(*a,12.6),(*b,3.6),.26); brace(p,(*b,12.6),(*a,3.6),.26)
        else: brace(p,(*a,12.6),(*b,3.6),.26)
        brace(p,(*a,-3.6),(*b,-3.6),.30); brace(p,(*a,-4.2),(*b,-19.),.24); brace(p,(*a,3.0),(*b,3.0),.30)
    # the name, on two sides of the edge
    for a,w in((pi/2,7.),(-pi,7.),(0,5.)): x,y=(R0+.03)*cos(a),(R0+.03)*sin(a); p.box((x,y,TOP-1.02),(w,.05,.92),CR,.02,rot=(0,0,a+pi/2)); p.at(x,y,TOP-1.02,rz=a+pi/2); p.box((0,-.029,0),(w*.88,.004,.62),'DECAL_HALCYON',0,uvr=(0,0,1,1),face='-y'); p.at()
    # hose reel, lockers with vests, fire post, bollards, windsock mast
    for x,y,a in((-12.6,-6.4,0),(-12.6,-4.6,0)): p.at(x,y,TOP,rz=pi/2); p.box((0,0,.55),(1.5,.55,1.1),ORN,.03,2,col=True); p.box((0,-.285,.55),(.70,.02,1.0),CR,.01); p.box((-.40,-.285,.55),(.70,.02,1.0),CR,.01) if False else None; p.box((.32,-.31,.62),(.03,.03,.22),ST,.008); p.box((0,-.30,.80),(.56,.004,.16),'DECAL_VESTS',0,uvr=(0,0,1,1),face='-y'); p.at()
    p.at(-13.1,-1.6,TOP); p.cyl((0,0,.75),.10,1.5,'PLAIN_c02a1e_.4_0',18,col=True); p.torus((.0,0,1.25),.34,.05,DM,28,10,'x'); p.torus((.09,0,1.25),.24,.075,'rubber#7a1e18',28,12,'x'); p.at()
    p.at(12.2,11.0,TOP); p.tube([(0,0,0),(0,0,6.4)],.055,CR,14); p.colbox((0,0,2),(.14,.14,4)); [p.torus((0,0,z),.075,.02,ORN,16,8) for z in(.2,3.2,6.3)]; p.cyl((0,0,6.55),.09,.18,DM,16); p.lathe([(.07,0),(.085,.05),(.06,.16),(0,.2)],REDL,16,c=(0,0,6.64)); p.at()
    lifering(p,(0,R0-.46,TOP+.62)); lifering(p,(-6,-(R0-.46),TOP+.62)); return p
def sock():
    p=P0('D_sock',(12.2,11.0,TOP+5.9)); p.torus((0,.10,0),.26,.012,ST,24,6,'y')
    def f(u,v): a=2*pi*u; R=.26-.13*v; return (R*cos(a)+.03*sin(v*9)*v,.10+2.3*v,R*sin(a)-.55*v*v+.03*sin(v*7+a)*v)
    for k in range(5): p.grid(lambda u,v,k=k:f(u,(k+v)/5),25,4,'cloth#e0641e' if k%2==0 else 'cloth#efe9dc'); 
    return p
# ------------------------------------------------------------------ the crane that fetches a pod out of the water
def crane():
    p=P0('D_crane'); x,y=-13.4,8.6; p.lathe([(.75,0),(.75,.12),(.52,.2),(.46,1.0),(.46,3.0),(.60,3.1),(.60,3.3)],ORN,32,c=(x,y,TOP)); bolts(p,(x,y,TOP+.13),.64,12,.025); p.colbox((x,y,TOP+1.6),(.95,.95,3.2)); ladder(p,x+.62,y,TOP,TOP+2.6,(1,0),False)
    b=P0('D_boom',(x,y,TOP+3.3)); b.cyl((0,0,.12),.62,.24,DM,32); b.box((0,-.1,.95),(1.15,1.5,1.45),CR,.05,2); b.box((.585,-.35,1.1),(.02,.7,.9),GLV,0); b.box((0,-.86,1.15),(.9,.02,.8),GLV,0); b.box((0,1.05,.8),(.95,1.0,.95),'PLAIN_4a4e52_.6_.4',.04,2)
    for s in(-1,1): b.tube([(s*.42,-.6,.6),(s*.34,-13.8,3.6)],.085,ORN,12); b.tube([(s*.42,-.6,1.9),(s*.30,-13.6,3.85)],.05,ORN,10)
    for i in range(15): t=i/15; u=(i+.5)/15; f=lambda t,z,s:(s*(.42-.10*t),-.6-13.2*t,(.6+3.0*t) if z else (1.9+1.95*t)); [b.tube([f(t,1,s),f(u,0,s),f((i+1)/15,1,s)],.022,ORN,6) for s in(-1,1)]; b.tube([f(t,1,-1),f(u,1,1),f((i+1)/15,1,-1)],.022,ORN,6)
    b.cyl((0,-13.75,3.75),.30,.10,DM,28,'x'); b.tube([(0,.6,2.3),(0,-13.75,4.06)],.013,ST,6); b.cyl((0,.55,1.95),.28,.8,ST,24,'x'); lamp_(b,(0,-9,2.35)); b.tube([(0,.9,1.6),(0,.4,4.2),(0,-1.2,2.4)],.05,DM,8)
    h=P0('D_hook',(0,-14.05,3.6),'D_boom'); h.tube([(0,0,0),(0,0,-3.4)],.012,ST,6); h.box((0,0,-3.6),(.34,.18,.46),ORN,.04,2); h.cyl((0,0,-3.52),.16,.20,DM,20,'x'); h.tube([(0,0,-3.84),(0,0,-4.0),(.09,0,-4.12),(.10,0,-4.25),(0,0,-4.34),(-.10,0,-4.26)],.028,ST,10,smoothn=4); return p
# ------------------------------------------------------------------ the research deck with the laboratory
BX0,BX1,BY0,BY1=16.2,41.,-9.2,9.2; HX0,HX1,HY0,HY1=26.2,39.6,-5.6,6.6; HZ=3.15
def research():
    p=P0('D_research'); w=BX1-BX0; d=BY1-BY0; cx,cy=(BX0+BX1)/2,0; sx,sy,sr=OX,OY,1.95
    # deck plate with a round hole for the shaft
    def plate(z,m,o):
        n=64; ring=[(sx+sr*cos(2*pi*i/n),sy+sr*sin(2*pi*i/n)) for i in range(n)]
        def out(a): # where a ray from the shaft leaves the rectangle
            c,s=cos(a),sin(a); t=1e9
            if c>1e-6: t=min(t,(BX1-o-sx)/c)
            if c<-1e-6: t=min(t,(BX0+o-sx)/c)
            if s>1e-6: t=min(t,(BY1-o-sy)/s)
            if s<-1e-6: t=min(t,(BY0+o-sy)/s)
            return t
        A=sorted(set([2*pi*i/n for i in range(n)]+[atan2(y-sy,x-sx)%(2*pi) for x in(BX0+o,BX1-o) for y in(BY0+o,BY1-o)])); A.append(A[0]+2*pi)
        for a,b in zip(A,A[1:]):
            k=6; q=lambda a,t:(sx+(sr+(out(a)-sr)*t)*cos(a),sy+(sr+(out(a)-sr)*t)*sin(a)); [p.poly([q(a,j/k),q(a,(j+1)/k),q(b,(j+1)/k),q(b,j/k)],m,0,tile=2.4) for j in range(k)]
    p.at(0,0,LAB); plate(0,'hull#8b9296',.2); p.at()
    for a,b in(((BX0,BY0),(BX1,BY0)),((BX1,BY0),(BX1,BY1)),((BX1,BY1),(BX0,BY1)),((BX0,BY1),(BX0,BY0))):
        L=hypot(b[0]-a[0],b[1]-a[1]); an=atan2(b[1]-a[1],b[0]-a[0]); c=((a[0]+b[0])/2,(a[1]+b[1])/2); n=(sin(an),-cos(an)); p.box((c[0]-n[0]*.12,c[1]-n[1]*.12,LAB-.15),(L+.02,.26,.32),CR,.02,2,rot=(0,0,an)); p.box((c[0]+n[0]*.012,c[1]+n[1]*.012,LAB-.15),(L*.97,.010,.12),ORN,0,rot=(0,0,an))
    for i in range(13): x=BX0+.5+i*(w-1)/12; abs(x-sx)>sr+.2 and p.box((x,0,LAB-.42),(.10,d-.5,.5),CR2,0)
    for y in(-8.2,1.2,8.2): p.box((cx,y,LAB-.86),(w-.6,.30,.44),CR2,.01)
    p.colbox((cx,(sy+sr+BY1)/2,LAB-.2),(w,BY1-sy-sr,.4)); p.colbox((cx,(sy-sr+BY0)/2,LAB-.2),(w,sy-sr-BY0,.4)); p.colbox(((BX0+sx-sr)/2,sy,LAB-.2),(sx-sr-BX0,2*sr,.4)); p.colbox(((BX1+sx+sr)/2,sy,LAB-.2),(BX1-sx-sr,2*sr,.4))
    leg(p,37.6,7.2,.62,LAB-1.05); leg(p,37.6,-7.2,.62,LAB-1.05); leg(p,24.6,7.2,.62,LAB-1.05)
    brace(p,(37.6,7.2,10.8),(37.6,-7.2,3.4),.18); brace(p,(37.6,-7.2,10.8),(37.6,7.2,3.4),.18); brace(p,(24.6,7.2,10.8),(37.6,7.2,3.4),.18); brace(p,(37.6,7.2,10.8),(24.6,7.2,3.4),.18); brace(p,(37.6,7.2,-4),(37.6,-7.2,-4),.2); brace(p,(24.6,7.2,-4),(37.6,7.2,-4),.2); brace(p,(10.5,10.5,3.0),(24.6,7.2,3.0),.22); brace(p,(10.5,10.5,-3.6),(24.6,7.2,-3.6),.22)
    # stairs down from the landing deck
    a=(R0-.02,-.30,TOP); stair(p,(R0-.1,-.0,TOP),(R0+4.3,-.0,LAB),1.55); E=[(BX0+.12,-.86),(BX0+.12,BY0+.12),(BX1-.12,BY0+.12),(BX1-.12,BY1-.12),(BX0+.12,BY1-.12),(BX0+.12,.86)]; rail(p,E,LAB)
    # behind the stairs the edge is closed too
    # ---- the house: posts, sill, big windows, roof that hangs over, everything screwed together from parts that came down by pod
    hx,hy=(HX0+HX1)/2,(HY0+HY1)/2; z0,z1=LAB,LAB+HZ
    def wall(a,b,ops): # ops: (from,to,z0,z1,kind)
        L=hypot(b[0]-a[0],b[1]-a[1]); u=((b[0]-a[0])/L,(b[1]-a[1])/L); an=atan2(u[1],u[0]); n=(u[1],-u[0]); q=lambda t,z,o=0:(a[0]+u[0]*t+n[0]*o,a[1]+u[1]*t+n[1]*o,z); xs=sorted({0,L,*[o[0] for o in ops],*[o[1] for o in ops]})
        def solid(t0,t1,za,zb):
            if t1-t0<.02 or zb-za<.02: return
            k=max(1,round((t1-t0)/1.25)); 
            for i in range(k):
                s,e=t0+(t1-t0)*i/k,t0+(t1-t0)*(i+1)/k; p.box(q((s+e)/2,(za+zb)/2,.045),(e-s-.012,.05,zb-za-.012),CR,.010,2,rot=(0,0,an)); p.box(q((s+e)/2,(za+zb)/2,-.045),(e-s,.03,zb-za),IN,0,rot=(0,0,an))
                [bolt(p,q(tt,zz,.074),.009,'z') for tt in(s+.07,e-.07) for zz in(za+.07,zb-.07)] if zb-za>.3 else None
            p.box(q((t0+t1)/2,(za+zb)/2),(t1-t0,.06,zb-za),DM,0,rot=(0,0,an)); p.colbox(q((t0+t1)/2,(za+zb)/2),(t1-t0,.16,zb-za),(0,0,an))
        for t0,t1 in zip(xs,xs[1:]):
            o=next((o for o in ops if o[0]<=t0+.01 and o[1]>=t1-.01),None)
            if not o: solid(t0,t1,z0,z1); continue
            solid(t0,t1,z0,o[2]); solid(t0,t1,o[3],z1); W=t1-t0; H=o[3]-o[2]
            if o[4]=='win':
                m=max(1,round(W/1.7))
                for i in range(m+1): t=t0+W*i/m; p.box(q(t,(o[2]+o[3])/2),(.09,.20,H),NVB,.012,2,rot=(0,0,an))
                for z in(o[2],o[3]): p.box(q((t0+t1)/2,z),(W+.09,.20,.09),NVB,.012,2,rot=(0,0,an))
                p.box(q((t0+t1)/2,(o[2]+o[3])/2),(W,.018,H),GLA,0,rot=(0,0,an)); p.colbox(q((t0+t1)/2,(o[2]+o[3])/2),(W,.10,H),(0,0,an)); p.box(q((t0+t1)/2,o[2]+.05,-.16),(W,.22,.035),WD,.008,rot=(0,0,an))
            else:
                for t in(t0,t1): p.box(q(t,(o[2]+o[3])/2),(.11,.24,H+.1),ORN,.015,2,rot=(0,0,an))
                p.box(q((t0+t1)/2,o[3]+.05),(W+.2,.26,.13),ORN,.015,2,rot=(0,0,an)); p.box(q((t0+t1)/2,z0+.012),(W,.34,.024),DM,.004,rot=(0,0,an))
    wall((HX0,HY1),(HX0,HY0),[(4.6,6.3,z0,z0+2.25,'door'),(.7,3.7,z0+.85,z0+2.45,'win'),(7.4,11.4,z0+.85,z0+2.45,'win')]); wall((HX0,HY0),(HX1,HY0),[(.8,5.8,z0+.85,z0+2.45,'win'),(7.2,9.4,z0+1.35,z0+2.25,'win')]); wall((HX1,HY0),(HX1,HY1),[(1.0,11.2,z0+.45,z0+2.65,'win')]); wall((HX1,HY1),(HX0,HY1),[(.8,12.6,z0+.45,z0+2.65,'win')])
    for x in(HX0,HX1):
        for y in(HY0,HY1): p.box((x,y,z0+HZ/2),(.22,.22,HZ+.04),NVB,.03,3)
    W_,D_=HX1-HX0,HY1-HY0; p.box((hx,hy,z0+.012),(W_-.1,D_-.1,.024),'confloor#8c9396',0) if False else None
    p.grid(lambda u,v:(HX0+.06+(W_-.12)*u,HY0+.06+(D_-.12)*v,z0+.018),15,13,'rubberfloor#5f6e74',smooth=False); p.grid(lambda u,v:(HX0+.06+(W_-.12)*u,HY0+.06+(D_-.12)*v,z1-.03),15,13,IN,smooth=False,flip=True)
    p.box((hx,hy,z1+.09),(W_+1.5,D_+1.5,.20),CR,.05,3); p.box((hx,hy,z1+.09),(W_+1.53,D_+1.53,.07),ORN,.01); p.box((hx,hy,z1+.20),(W_+1.1,D_+1.1,.04),'hull#8b9296',0); p.colbox((hx,hy,z1+.09),(W_+1.5,D_+1.5,.24)); p.box((hx,hy,z1-.05),(W_+1.4,D_+1.4,.03),CR2,0)
    for i in range(7): y=HY0+.8+i*(D_-1.6)/6; p.box((hx,y,z1-.10),(W_-.3,.10,.14),WD,.01)
    # light under the beams
    for x in(28.8,33.,37.2):
        for y in(-3.4,.6,4.4): p.box((x,y,z1-.20),(1.5,.12,.06),DM,.012); p.box((x,y,z1-.235),(1.42,.08,.012),WRM,0)
    # on the roof: panels, dome, wind mills, mast foot, cases
    for i in range(5):
        for j in range(2): p.at(28.0+i*1.75,-3.6+j*3.2,z1+.55,rx=.22); p.box((0,0,0),(1.6,2.7,.05),'solar',.008); p.box((0,0,-.04),(1.64,2.74,.03),ST,.004); p.at(); [p.tube([(28.0+i*1.75+s*.6,-3.6+j*3.2+t,z1+.2),(28.0+i*1.75+s*.6,-3.6+j*3.2+t,z1+.55+t*.22)],.02,ST,6) for s in(-1,1) for t in(-1.,1.)]
    p.lathe([(0,0),(1.0,0),(1.02,.25),(.85,.32)],LG,36,c=(37.9,4.7,z1+.2)); p.lathe([(.86,0),(1.18,.5),(1.22,.95),(1.05,1.45),(.62,1.85),(0,2.0)],'PLAIN_ebe8df_.45_0',48,c=(37.9,4.7,z1+.5)); [p.tube([(37.9+1.225*cos(a)*k,4.7+1.225*sin(a)*k,z1+.5+zz) for k,zz in((.72,0),(.965,.5),(1.,.95),(.86,1.45),(.51,1.85),(0,2.01))],.010,LG,6,smoothn=3) for a in [2*pi*i/8 for i in range(8)]]
    p.box((29.2,5.4,z1+.55),(1.6,1.0,.8),LG,.04,2); [p.box((29.2-.6+i*.2,4.885,z1+.55),(.09,.02,.6),DM,0) for i in range(7)]; p.cyl((29.2,5.4,z1+.97),.36,.06,DM,28)
    # outside: table and chairs by the rail, planter, tanks, cases of finds, cable drum, hydrophone winch
    p.at(23.2,5.6,LAB); p.cyl((0,0,.72),.55,.04,WD,36,col=True); p.tube([(0,0,0),(0,0,.7)],.04,ST,12); p.cyl((0,0,.015),.32,.03,DM,28); p.at()
    for a in(.4,2.5,4.4):
        p.at(23.2+1.05*cos(a),5.6+1.05*sin(a),LAB,rz=a+pi/2); p.box((0,0,.44),(.46,.44,.045),CLO2,.02,2); p.box((0,.22,.72),(.46,.05,.50),CLO2,.02,2,rot=(-.16,0,0)); [p.tube([(sx_*.2,sy_*.19,0),(sx_*.19,sy_*.18,.42)],.014,ST,8) for sx_ in(-1,1) for sy_ in(-1,1)]; p.at()
    for k,(x,y,c) in enumerate(((18.0,8.0,NVB),(19.3,8.0,CR2),(18.0,6.7,ORN))): p.box((x,y,LAB+.42),(1.15,1.0,.84),c,.04,2,col=True); [p.box((x+s*.42,y,LAB+.42),(.05,1.04,.88),DM,.008) for s in(-1,1)]; [p.box((x,y-.51,LAB+.62),(.16,.03,.05),ST,.006)]
    p.at(40.2,-7.3,LAB); p.box((0,0,.20),(1.3,1.1,.12),DM,.02); [p.box((s*.52,0,.62),(.08,.8,.9),ORN,.02) for s in(-1,1)]; p.cyl((0,0,.72),.40,.90,'rubber#1d2326',28,'x'); [p.cyl((s*.44,0,.72),.52,.04,ST,32,'x') for s in(-1,1)]; [p.torus((-.36+.09*i,0,.72),.41,.045,'rubber#1d2326',28,8,'x') for i in range(9)]; p.colbox((0,0,.6),(1.2,1.1,1.2)); p.tube([(0,-.40,.92),(0,-1.55,1.5),(0,-2.05,1.42),(0,-2.2,1.0)],.05,ORN,10,smoothn=3); p.tube([(0,-2.2,1.0),(0,-2.22,-14)],.012,BK,6); p.at()
    lifering(p,(30.,BY0+.22,LAB+.62)); lifering(p,(38.,BY1-.22,LAB+.62)); ladder(p,19.,BY0-.02,-2.6,LAB,(0,-1)); ladder(p,33.,BY1+.02,-2.6,LAB,(0,1))
    # the head of the shaft: a drum with a door, a glass lantern on it
    p.lathe([(2.10,0),(2.10,.5)],CR,56,c=(OX,OY,LAB),cap=False); p.torus((OX,OY,LAB+.5),2.10,.05,ORN,56,10); p.torus((OX,OY,LAB+2.55),2.10,.09,ORN,56,10)
    for i in range(16):
        a=2*pi*i/16+pi/16; da=pi/16; door=abs(((a-pi/2+pi)%(2*pi))-pi)<.45
        p.tube([(OX+2.1*cos(a-da),OY+2.1*sin(a-da),LAB+.0 if door else LAB+.5),(OX+2.1*cos(a-da),OY+2.1*sin(a-da),LAB+2.55)],.035,CR,10)
        if door: continue
        p.poly([(OX+2.1*cos(a-da),OY+2.1*sin(a-da),LAB+.5),(OX+2.1*cos(a+da),OY+2.1*sin(a+da),LAB+.5),(OX+2.1*cos(a+da),OY+2.1*sin(a+da),LAB+2.55),(OX+2.1*cos(a-da),OY+2.1*sin(a-da),LAB+2.55)],GLA) if False else p.box((OX+2.08*cos(a),OY+2.08*sin(a),LAB+1.52),(.012,.80,2.03),GLA,0,rot=(0,0,a)); p.colbox((OX+2.1*cos(a),OY+2.1*sin(a),LAB+1.25),(.12,.85,2.5),(0,0,a))
    p.lathe([(2.5,0),(2.55,.06),(2.3,.20),(1.2,.48),(0,.55)],CR,56,c=(OX,OY,LAB+2.62)); ann(p,(OX,OY),.01,2.5,LAB+2.615,IN,up=False,k=6); p.torus((OX,OY,LAB+2.60),1.25,.045,WRM,48,8); p.colbox((OX,OY,LAB+2.85),(3.6,3.6,.4))
    return p
# ------------------------------------------------------------------ down below: shaft, and the room of glass
def below():
    p=P0('D_below'); z1=LAB; ro=1.95
    p.lathe([(ro,OZ+3.3),(ro,-1.)],WET,56,c=(OX,OY,0),cap=False,tile=3); p.lathe([(ro,-1.),(ro*1.004,.5),(ro,3.)],TID,56,c=(OX,OY,0),cap=False); p.lathe([(ro,3.),(ro,z1-.02)],LG,56,c=(OX,OY,0),cap=False); [p.torus((OX,OY,z),ro+.02,.06,DM,56,8) for z in(3.,6.1,9.2)]
    IN_=[(1.80,z1-.03),(1.80,OZ+3.3)]; p.lathe(IN_,CR2,56,c=(OX,OY,0),cap=False); p.lathe([(ro,z1),(1.80,z1)],DM,56,c=(OX,OY,0),cap=False)
    for i in range(10): z=OZ+4.4+i*2.05; p.torus((OX,OY,z),1.79,.03,ST,56,8); [p.box((OX+1.77*cos(a),OY+1.77*sin(a),z+.35),(.03,.20,.05),WRM,.004,rot=(0,0,a)) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
    for i in range(20): a=2*pi*i/20; p.colbox((OX+1.88*cos(a),OY+1.88*sin(a),(z1+OZ+3.35)/2),(.16,.62,z1-OZ-3.35),(0,0,a))
    for s in(-1,1): p.box((OX+s*1.70,OY,(z1+OZ+.2)/2),(.07,.10,z1-OZ-.4),ST,0) # guides of the lift
    ladder(p,OX,OY-1.78,OZ+.1,LAB-.05,(0,1),False)
    # the room: twelve ribs of bronze, panes between them, a floor with a window in it
    c=(OX,OY); n=12; H=3.35
    def prof(t): # floor to roof
        a=-.50*pi*.62+t*pi*.80; return OR*cos(a*.93)**.55 if False else OR*(1-abs(2*t-1)**3.2*.30),OZ+H*t
    T=[i/12 for i in range(13)]
    for i in range(n):
        a=2*pi*i/n; p.tube([(c[0]+prof(t)[0]*cos(a),c[1]+prof(t)[0]*sin(a),prof(t)[1]) for t in T],.085,BR,14); p.tube([(c[0]+(prof(t)[0]+.10)*cos(a),c[1]+(prof(t)[0]+.10)*sin(a),prof(t)[1]) for t in T],.05,WET,10)
        [bolt(p,(c[0]+(prof(t)[0]-.085)*cos(a),c[1]+(prof(t)[0]-.085)*sin(a),prof(t)[1]),.014) for t in T[1:-1]]
        am=a+pi/n; g=lambda u,v,o=0:((c[0]+(prof(v)[0]+o)*cos(a+2*pi/n*u)),(c[1]+(prof(v)[0]+o)*sin(a+2*pi/n*u)),prof(v)[1]); p.grid(lambda u,v:g(u,v),7,13,GLA,flip=False); p.colbox((c[0]+(OR+.06)*cos(am),c[1]+(OR+.06)*sin(am),OZ+H/2),(.2,2.35,H),(0,0,am))
    for t,rr in((0,.13),(.42,.05),(1,.12)): R,z=prof(t); p.torus((c[0],c[1],z),R,rr,BR,72,12)
    ann(p,c,1.35,3.05,OZ+.02,'wood#dcb488',k=6); ann(p,c,3.05,OR*.74,OZ+.02,DM); p.lathe([(3.02,OZ+.035),(3.08,OZ+.035)],BR,72,c=(*c,0)); p.lathe([(0,OZ-.12),(3.2,OZ-.12),(3.2,OZ+.0)],WET,72,c=(*c,0)); p.lathe([(0,OZ-.35),(2.6,OZ-.35),(3.3,OZ-.10)],WET,72,c=(*c,0),cap=False); ann(p,c,.01,1.36,OZ+.015,FL); p.colbox((*c,OZ-.1),(8.2,8.2,.24))
    R1=prof(1)[0]; ann(p,c,1.80,R1,OZ+H,IN,up=False,k=6); p.lathe([(1.95,OZ+H+.30),(2.6,OZ+H+.26),(R1+.1,OZ+H+.02)],WET,72,c=(*c,0),cap=False)
    for i in range(24): a=2*pi*i/24; p.colbox((c[0]+2.55*cos(a),c[1]+2.55*sin(a),OZ+H+.12),(1.4,.75,.2),(0,0,a))
    p.torus((c[0],c[1],OZ+H-.03),2.45,.03,'EMIT_8fd8e8_3',72,8); p.torus((c[0],c[1],OZ+H-.03),2.75,.02,BR,72,8)
    # a bench that follows the wall, with cushions, broken where the desk stands and where one steps out of the lift
    for i in range(16):
        a=2*pi*(i+.5)/16
        if 0.95<a<2.2: continue
        f=lambda u,v,q=a:((c[0]+(2.42+.50*v)*cos(q+(u-.5)*.36)),(c[1]+(2.42+.50*v)*sin(q+(u-.5)*.36)),OZ+.44); p.at(); p.grid(lambda u,v:(f(u,v)[0],f(u,v)[1],OZ+.47-.05*(2*v-1)**6-.03*(2*u-1)**8),9,9,CLO); p.grid(lambda u,v:(c[0]+(2.42+.0*v)*cos(a+(u-.5)*.36),c[1]+2.42*sin(a+(u-.5)*.36),OZ+.43*v),7,3,WD); p.grid(lambda u,v:(c[0]+(2.90+.10*v)*cos(a+(u-.5)*.36),c[1]+(2.90+.10*v)*sin(a+(u-.5)*.36),OZ+.46+.34*v-.0),9,7,CLO,flip=True); p.colbox((c[0]+2.68*cos(a),c[1]+2.68*sin(a),OZ+.23),(.56,1.0,.46),(0,0,a))
    # the listening desk, to the north
    p.at(c[0],c[1]+2.35,OZ); p.box((0,.10,.74),(2.1,.66,.05),WD,.02,2); [p.box((s*.92,.12,.36),(.06,.52,.72),NVB,.01) for s in(-1,1)]; p.colbox((0,.1,.4),(2.1,.66,.8))
    for s,k in((-.62,'SCR_shear'),(0,'SCR_sspec'),(.62,'SCR_swave')): vis(p,(s,.22,1.06),.56,.44,k,DM,.05); p.tube([(s,.24,.77),(s,.24,.9)],.02,ST,8)
    for i in range(6): knob(p,(-.55+i*.22,-.10,.785),.020,.03)
    p.torus((.84,-.05,.80),.07,.016,BK,20,8); p.torus((.84,.05,.80),.07,.016,BK,20,8); p.at(); return p
def lift():
    p=P0('D_lift',(OX,OY,LAB)); R=1.42; p.cyl((0,0,-.05),R,.10,FL,48); p.torus((0,0,-.05),R,.045,ORN,48,8); p.colbox((0,0,-.06),(2.35,2.35,.12)); [p.colbox((R*.94*cos(a),R*.94*sin(a),.5),(.05,.55,1.0),(0,0,a)) for a in [2*pi*i/16 for i in range(16)] if not(1.0<a<2.15 or 4.5<a<4.9)]
    A=[a for a in [2*pi*i/32 for i in range(33)] if not 1.0<a<2.15]
    for lo,hi in((2.16,2*pi+.98),): L=[(R*cos(lo+(hi-lo)*i/40),R*sin(lo+(hi-lo)*i/40)) for i in range(41)]; [p.tube([(x,y,z) for x,y in L],.018 if z<1 else .026,CR if z>1 else ST,8) for z in(.35,.7,1.05)]; [p.tube([(x,y,0),(x,y,1.05)],.018,CR,8) for x,y in L[::4]]
    p.box((1.18,.62,1.12),(.10,.24,.34),DM,.02,2,rot=(0,0,.48)); p.box((1.125,.592,1.18),(.006,.16,.12),'SCR_slift',0,uvr=(0,0,1,1),face='-x',rot=(0,0,.48)); [p.cyl((1.12,.59+0,1.03+k*.06),.018,.02,WRM if k else CYA,14,'x',rot=(0,0,.48)) for k in(0,1)]; p.tube([(1.25,.65,0),(1.25,.65,1.0)],.025,ST,8)
    for s in(-1,1): p.box((s*1.56,0,.4),(.20,.24,.9),DM,.03); [p.cyl((s*1.66,0,z),.05,.05,BR,16,'y') for z in(.1,.7)]
    return p
def slider(n,x,y,w,h,ax):
    p=P0(n,(x,y,LAB)); p.box((0,0,h/2),(.05,w,h) if ax=='x' else (w,.05,h),CR,.012,2); p.box((0,0,h*.60),(.06,w*.62,h*.55) if ax=='x' else (w*.62,.06,h*.55),GLV,0); [p.box((s*.04,w*.38,1.05),(.03,.03,.34),ST,.008) for s in(-1,1)] if ax=='x' else None; [p.box((0,0,z),(.066,w*.96,.05),ORN,0) for z in(.35,)] if ax=='x' else None; return p
# ------------------------------------------------------------------ inside the laboratory
def lab():
    p=P0('D_lab'); z=LAB+.02
    # the long bench under the north window, and what lies on it
    p.box((33.2,6.12,z+.88),(10.6,.78,.05),WD,.015,2); p.colbox((33.2,6.12,z+.45),(10.6,.78,.9))
    for i in range(7): x=28.6+i*1.55; p.box((x,6.14,z+.42),(1.42,.62,.80),IN if i%3 else NVB,.012,2); [p.box((x,5.82,z+.18+k*.26),(1.30,.014,.22),CR if i%3 else NVB,.008) for k in range(3)]; [p.tube([(x-.12,5.80,z+.24+k*.26),(x-.12,5.78,z+.24+k*.26),(x+.12,5.78,z+.24+k*.26),(x+.12,5.80,z+.24+k*.26)],.007,ST,6) for k in range(3)]
    p.at(29.4,6.1,z+.905); p.box((0,0,.03),(.26,.32,.06),WH,.02,2); p.tube([(0,.12,.05),(0,.13,.30),(0,.02,.42)],.030,WH,12,smoothn=3); p.cyl((0,-.03,.42),.030,.16,BK,16,rot=(-.5,0,0)); p.cyl((0,-.05,.14),.06,.02,DM,24); p.cyl((.09,.12,.2),.025,.05,BK,14,'x'); p.at() # microscope
    for i,(x,h,c) in enumerate(((30.6,.34,'GLASS_clear'),(30.95,.26,'GLASS_clear'),(31.25,.40,'GLASS_clear'))): p.lathe([(0,0),(.11,0),(.115,.02),(.115,h),(.118,h+.01)],c,28,c=(x,6.2,z+.905)); p.lathe([(0,.01),(.108,.01),(.108,h*.7),(0,h*.7)],('EMIT_1f8f9c_0.25','EMIT_2f6fa8_0.25','EMIT_5fa88c_0.25')[i],24,c=(x,6.2,z+.905))
    for i in range(9): x=32.3+i*.11; p.cyl((x,6.25,z+.99),.022,.16,'GLASS_clear',12); p.cyl((x,6.25,z+.96),.018,.09,('EMIT_2fa3b0_0.3','EMIT_9c5f8f_0.3','EMIT_c9b06a_0.3')[i%3],10); 
    p.box((32.74,6.25,z+.935),(1.06,.09,.03),ST,.004); p.box((35.0,6.2,z+1.02),(.9,.5,.22),CR,.03,2); vis(p,(35.0,6.18,z+1.42),.86,.50,'SCR_sfold',DM,.05); vis(p,(36.4,6.18,z+1.30),.70,.44,'SCR_slog',DM,.05); p.tube([(37.6,6.3,z+.9),(37.6,6.3,z+1.3),(37.3,6.0,z+1.5)],.014,BK,8,smoothn=3); p.lathe([(.02,.10),(.08,.0),(.078,.0),(.015,.09)],NVB,20,c=(37.28,5.98,z+1.42)); p.cyl((37.28,5.98,z+1.425),.055,.01,WRM,16)
    # the wave table: the bay and what the sea will do, as a picture one can walk round
    p.at(32.8,1.0,z); p.lathe([(.5,0),(.55,.04),(.30,.12),(.26,.6),(.9,.76),(1.02,.80),(1.02,.86),(.95,.87)],NVB,48,cap=False); p.cyl((0,0,.862),.955,.01,BK,64); p.box((0,0,.872),(1.78,1.78,.002),'SCR_stable',0,uvr=(0,0,1,1),face='+z') ; p.torus((0,0,.865),.985,.03,BR,64,10); p.colbox((0,0,.43),(1.7,1.7,.88)); p.at()
    # bunk, galley, shelf of books and finds, sofa, plants
    p.at(38.4,-3.6,z); p.box((0,0,.22),(1.9,3.2,.44),WD,.02,2); p.box((0,0,.52),(1.82,3.1,.18),CLO2,.07,4); p.box((0,1.15,.66),(1.5,.55,.16),WP if False else 'cloth#efe9dc',.07,4); p.box((0,-.55,.625),(1.86,1.9,.07),CLO,.03,3); p.colbox((0,0,.32),(1.9,3.2,.64)); p.at()
    p.at(30.2,-5.12,z); p.box((0,0,.45),(3.4,.64,.86),NVB,.012,2); p.box((0,0,.90),(3.44,.68,.04),'PLAIN_e8e6df_.25_0',.012,2); p.colbox((0,0,.45),(3.4,.66,.9)); p.box((-1.0,0,.905),(.56,.42,.04),ST,.03,3); p.tube([(-1.0,.24,.92),(-1.0,.24,1.18),(-1.0,.06,1.20)],.014,ST,10,smoothn=3); p.cyl((.6,0,.925),.13,.012,BK,28); p.cyl((1.0,.05,.925),.10,.012,BK,28); p.lathe([(0,0),(.09,0),(.11,.04),(.10,.14),(.04,.19),(0,.19)],ORN,28,c=(.6,0,.935)); p.tube([(.68,0,1.03),(.78,0,1.09)],.012,ORN,8); [p.box((-1.2+k*.86,-.0,.45),(.82,.66,.80),CR if k%2 else NVB,.008) for k in range(4)] if False else None
    [p.lathe([(0,0),(.035,0),(.04,.085),(.036,.085),(.032,.01),(0,.01)],c,18,c=(1.42+dx,dy,.92)) for dx,dy,c in((0,.1,WH),(.12,.02,ORN),(.02,-.12,NVB))]; p.at()
    p.at(26.62,-3.4,z); p.box((0,0,1.0),(.36,2.6,2.0),WD,.012,2) if False else None
    for y in(-1.3,-.43,.43,1.3): p.box((0,y,.95),(.36,.035,1.9),WD,.006)
    for k in range(5): p.box((0,0,.06+k*.45),(.36,2.62,.03),WD,.006)
    p.colbox((0,0,.95),(.36,2.62,1.9)); R=random.Random(8)
    for k in range(4):
        for b in range(3):
            y=-1.26+b*.87; e=y+.80
            if (k,b) in((1,1),(2,2),(3,0)): p.lathe([(0,0),(.12,0),(.16,.08),(.13,.2),(.05,.26),(0,.27)],('PLAIN_d9c9a8_.6_0','PLAIN_8fb8bc_.3_.1','PLAIN_c98f7a_.5_0')[b],24,c=(0,y+.3,.075+k*.45)); continue
            while y<e-.06: w=R.uniform(.022,.055); h=R.uniform(.22,.33); p.box((.02,y+w/2,.075+k*.45+h/2),(R.uniform(.18,.25),w-.003,h),R.choice(['cloth#7a3b30','cloth#2f4a5e','cloth#c9b98f','cloth#4d5f4a','cloth#8a6a46','cloth#b0532e']),.003); y+=w
    p.at(); p.at(36.2,.9,z)
    for dx,dy,a in((0,0,0),): p.box((0,0,.24),(.92,2.2,.30),CLO,.06,4); p.box((.40,0,.58),(.24,2.2,.62),CLO,.09,4); [p.box((0,s*1.05,.44),(.86,.22,.50),CLO,.08,4) for s in(-1,1)]; [p.box((-.05,s*.48,.44),(.74,.90,.16),CLO,.06,4) for s in(-1,1)]; p.colbox((.05,0,.35),(.95,2.3,.7)); p.box((.18,.55,.66),(.14,.42,.40),CLO2,.06,4,rot=(0,.3,.2))
    p.at(); p.box((34.6,1.0+1.9,z+.012),(2.4,1.7,.012),'cloth#a8543a',.004)
    for x,y,h in((39.0,5.2,1.),(27.1,5.7,.8)):
        p.lathe([(0,0),(.17,0),(.23,.34),(.235,.40),(.20,.40),(.19,.36),(0,.36)],ORN,28,c=(x,y,z)); p.cyl((x,y,z+.36),.19,.01,'dirt',20)
        for i in range(13): a=i*2.4; l=h*(.5+.5*r.random()); w=.05+.03*r.random(); p.grid(lambda u,v:(x+cos(a)*(.05+l*.55*v**1.4)-sin(a)*w*(u-.5)*2*sin(pi*min(1,v*.93+.05)),y+sin(a)*(.05+l*.55*v**1.4)+cos(a)*w*(u-.5)*2*sin(pi*min(1,v*.93+.05)),z+.36+l*(v*1.1-.55*v*v*v)+.02*abs(u-.5)),5,9,'PLAIN_3f7a4c_.55_0_leaf')
    vis(p,(HX0+.18,1.3,z+1.6),.02,.02,BK,DM,.02) if False else None; p.at(HX0+.10,2.6,z+1.62,rz=-pi/2) if False else p.at()
    return p
# ------------------------------------------------------------------ stairs to the water, gangway, floating dock
def dockstairs():
    p=P0('D_stairs'); y0=-(R0+.95); y1=y0-1.75
    # platform outside the gap in the rail, then two flights along the edge, then the low landing
    X=[(-6.4,0)]; gx=0
    p.box((.62,-(R0+.35),TOP-.05),(2.1,1.5,.08),GRA,0); p.colbox((.62,-(R0+.35),TOP-.1),(2.1,1.5,.2)); p.box((.62,y0-.0,TOP-.05),(2.1,1.5,.08),GRA,0); p.colbox((.62,y0,TOP-.1),(2.1,1.5,.2))
    a=(-.40,y0,TOP); m1=(-8.2,y0,9.6); stair(p,a,m1,1.4); p.box((-9.2,(y0+y1)/2,9.55),(2.1,3.3,.08),GRA,0); p.colbox((-9.2,(y0+y1)/2,9.5),(2.1,3.3,.2)); stair(p,(-8.2,y1,9.6),(-.4,y1,4.0),1.4); p.box((1.3,y1-.2,3.95),(3.5,2.3,.08),GRA,0); p.colbox((1.3,y1-.2,3.9),(3.5,2.3,.2))
    rail(p,[(1.67,-(R0+.35)+.7),(1.67,y0-.75),(-.38,y0-.75)],TOP); rail(p,[(-8.15,y0+.78),(-10.22,y0+.78),(-10.22,y1-.82),(-8.15,y1-.82)],9.6); rail(p,[(-.42,y1+.95),(3.02,y1+.95),(3.02,y1-1.32)],4.0); rail(p,[(-.42,y1-.80),(-.42,y1-1.32),(.55,y1-1.32)],4.0)
    for x,y in((-9.9,y0+.5),(-9.9,y1-.5),(2.8,y0+.2),(2.8,y1-1.0)): p.tube([(x,y,1.6),(x,y,9.5 if x<0 else 15.)],.10,LG,14)
    for (a_,b_) in(((-9.9,y0+.5,9.4),(-10.5,-10.5,3.4)),((-9.9,y1-.5,9.4),(-10.5,-10.5,2.4)),((2.8,y1-1.,3.6),(10.5,-10.5,3.2)),((2.8,y0+.2,14.2),(10.5,-10.5,10.5)),((-9.9,y1-.5,1.8),(2.8,y1-1.,1.8)),((2.8,y1-1.,1.8),(10.5,-10.5,2.6))): brace(p,a_,b_,.10)
    return p,y1
GY=-(R0+.95)-1.75-1.35
def gangway():
    """hangs on the low landing and rolls on the dock: turned about its upper edge by the game"""
    p=P0('D_gang',(1.75,GY,4.0)); L=9.6; [p.box((s*.72,-L/2,.02),(.08,L,.24),CR,.012) for s in(-1,1)]; p.box((0,-L/2,.03),(1.36,L,.05),GRA,0); [p.box((0,-.35-i*.45,.065),(1.34,.04,.03),ORN,.006) for i in range(int(L/.45))]; p.cyl((0,0,0),.05,1.6,ST,16,'x'); [p.cyl((s*.62,-L+.02,-.02),.12,.12,'rubber#24272a',24,'x') for s in(-1,1)]; p.colbox((0,-L/2,-.03),(1.44,L,.14))
    for s in(-1,1): rail(p,[(s*.72,-.1),(s*.72,-L+.15)],.10,kick=False)
    return p
def dock():
    """the floating dock: middle of its deck is the origin; the deck lies .95 above the water"""
    p=P0('D_dock',(3.0,GY-11.4,.95)); W=22.; D=4.2
    for i in range(5):
        x=-W/2+2.2+i*4.4; p.box((x,0,-.62),(4.1,D-.3,.92),'PLAIN_3a4650_.7_0',.16,4); p.box((x,0,-1.0),(4.12,D-.28,.12),WET,.05,2)
        for k in range(24): p.box((x-2.1+.0875+k*.183,0,-.035),(.165,D,.045),DKW,.006,1)
    for s in(-1,1): p.box((0,s*(D/2+.06),-.13),(W+.1,.12,.24),CR2,.02,2); [p.cyl((-W/2+1.2+i*2.2,s*(D/2+.24),-.20),.17,.7,'rubber#1e2224',22) for i in range(10)]
    for s in(-1,1): p.box((s*(W/2+.02),0,-.13),(.12,D+.2,.24),CR2,.02,2)
    p.colbox((0,0,-.55),(W+.1,D+.2,1.1))
    for x in(-9.6,-5.6,-1.6,2.4,6.4,9.8): # cleats
        p.at(x,-D/2+.24,0); p.box((0,0,.02),(.30,.14,.04),DM,.01); p.tube([(-.24,0,.17),(-.08,0,.15),(.08,0,.15),(.24,0,.17)],.030,ST,12,smoothn=2); [p.tube([(s*.07,0,.02),(s*.06,0,.15)],.028,ST,10) for s in(-1,1)]; p.at()
    for x in(-10.4,-5.2,5.2,10.4): p.tube([(x,D/2-.25,0),(x,D/2-.25,2.5)],.045,CR,12); p.box((x,D/2-.25,2.55),(.20,.20,.10),DM,.02); p.box((x,D/2-.25,2.47),(.15,.15,.06),WRM,.01); p.colbox((x,D/2-.25,1.2),(.12,.12,2.4))
    # rubbing rails up the two piles that hold it in place
    for x in(-8.,8.): p.lathe([(.36,-26),(.36,-1.4)],WET,28,c=(x,D/2+.75,0),cap=False,tile=2); 
    ladder(p,-W/2+3.2,-D/2-.08,-2.6,-.05,(0,-1),False); ladder(p,W/2-3.0,-D/2-.08,-2.6,-.05,(0,-1),False); lifering(p,(5.2,D/2-.36,1.2)); lifering(p,(-5.2,D/2-.36,1.2))
    p.box((-9.6,1.3,.32),(1.9,.8,.62),ORN,.04,2,col=True); p.box((-9.6,.885,.40),(1.0,.004,.22),'DECAL_FLOATS',0,uvr=(0,0,1,1),face='-y'); [p.torus((8.8+.03*k,1.2,.05+k*.05),.32-.01*k,.026,'cloth#c9b183',28,8) for k in range(5)]
    p.at(3.2,1.55,0); p.box((0,0,.55),(.5,.4,1.1),NVB,.03,2,col=True); p.box((0,-.205,.85),(.36,.004,.26),'SCR_sdock',0,uvr=(0,0,1,1),face='-y'); p.at(); return p
def piles():
    p=P0('D_piles')
    for x in(-5.,11.): p.lathe([(.34,2.6),(.34,4.6),(.05,5.1),(0,5.1)],CR,28,c=(x,GY-11.4+2.85,0)); p.lathe([(.342,-1),(.345,2.6)],TID,28,c=(x,GY-11.4+2.85,0),cap=False); p.lathe([(.35,-26),(.345,-1)],WET,28,c=(x,GY-11.4+2.85,0),cap=False,tile=2); p.torus((x,GY-11.4+2.85,4.4),.36,.03,REDL if x<0 else GRNL,28,8); p.colbox((x,GY-11.4+2.85,-10),(.6,.6,30))
    return p
def buoy(n,col,light,top):
    p=P0(n,(60 if col==ORN else 66,0,0)); p.lathe([(0,-1.7),(.10,-1.68),(.12,-.75),(.55,-.62),(1.02,-.30),(1.10,.10),(1.02,.34),(.60,.46),(0,.48)],col,48); p.torus((0,0,.02),1.10,.07,BK,48,10); p.lathe([(1.105,-.32),(1.0,-.5),(.6,-.66)],WET,48,cap=False)
    for a in [2*pi*i/4+pi/4 for i in range(4)]: p.tube([(.62*cos(a),.62*sin(a),.42),(.26*cos(a),.26*sin(a),2.4)],.030,col,10); p.torus((.95*cos(a),.95*sin(a),.40),.08,.018,ST,14,8,'x' if abs(cos(a))>.8 else 'y')
    for z,q in((1.0,.51),(1.7,.385),(2.4,.27)): p.torus((0,0,z),q,.018,col,28,8)
    p.cyl((0,0,2.42),.24,.06,DM,28); p.lathe([(.10,0),(.12,.04),(.12,.22),(.07,.28),(0,.30)],light,24,c=(0,0,2.45)); p.box((0,-.36,1.2),(.46,.02,.34),'solar',.004,rot=(-.35,0,0)); 
    if top=='wave': p.tube([(0,0,2.7),(0,0,3.7)],.012,ST,6); [p.lathe([(0,0),(.05,.02),(.06,.06)],WH,14,c=(.18*cos(a),.18*sin(a),3.62)) for a in(0,2.1,4.2)]; [p.tube([(0,0,3.65),(.18*cos(a),.18*sin(a),3.65)],.006,ST,5) for a in(0,2.1,4.2)]; p.box((0,-.565,.95),(.4,.004,.14),'DECAL_WAVE 3',0,uvr=(0,0,1,1),face='-y')
    p.colbox((0,0,-.1),(1.7,1.7,1.0)); return p
deck(); sock(); crane(); research(); below(); lift(); slider('A_lab1',HX0,HY1-4.6-.425,.86,2.24,'x'); slider('A_lab2',HX0,HY1-4.6-1.275,.86,2.24,'x'); lab(); dockstairs(); gangway(); dock(); piles(); buoy('B_lane',ORN,WRM,'lamp'); buoy('B_wave',NVB,CYA,'wave')
# what moves has its solids in its own axes; everything else goes into one body
OWN=dict(D_lift='COL_lift',D_gang='COL_gang',D_dock='COL_dock',B_lane='COL_buoy')
def body(n,L):
    bm=bmesh.new(); [bmesh.ops.create_cube(bm,size=1,matrix=t@M.Diagonal((*d,1))) for t,d in L]; me=bpy.data.meshes.new(n); me.materials.append(mat('darkmetal')); bm.to_mesh(me); bm.free(); q=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(q); q.hide_render=True; return q
ST_=[]
for q in ALLP:
    n=q.name; c=list(q.cols); o=q.build()
    if n in OWN: b=body(OWN[n],c); b.location=o.location
    elif n!='B_wave': ST_+=[(M.Translation(o.location)@t,d) for t,d in c]
body('COL_deck',ST_); K_.ALLCOLS.clear(); print('tris',{o.name:sum(len(f.vertices)-2 for f in o.data.polygons) for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('COL')})
VIEW=dict(all=((-46,-52,30),(8,-4,7),32),lab=((14,-26,20),(30,2,13),30),low=((46,-40,3.5),(12,-8,6),30),stairs=((-14,-44,12),(0,-20,7),30),room=((27.2,-4.6,14.3),(34,4,13.6),20),obs=((OX-2.6,OY-2.2,OZ+1.7),(OX+1.4,OY+3.2,OZ+1.1),16),under=((OX+11,OY-9,OZ+2.4),(OX,OY,OZ+2.),28),dock=((17,-44,4.2),(2,-29,1.),30),pad=((-11,-13,TOP+2.),(2,8,TOP+.5),24),buoys=((58,-8,3),(63,0,.8),30))
if arg('shot'):
    os.makedirs(SCR,exist_ok=True); W_=[a for a in sys.argv if a in VIEW] or list(VIEW); [light((29+i*4,.5,LAB+2.7),120,(1,.86,.68),1.) for i in range(3)]; light((OX,OY,OZ+2.9),120,(.7,.95,1.),1.5)
    for k in W_:
        e,t,l=VIEW[k]; i=k in('room','obs'); render(f'{SCR}/sd_{k}.jpg',e,t,l,res=(960,540),samples=16,sun=(-.6,.5,.45),sun_e=0 if k=='obs' else 3.2,sky=(.05,.22,.27) if k in('obs','under') else (.45,.66,.72),sky_e=.9)
if not arg('noexp'): bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('COL')],16,1.8); export('seradeck')
