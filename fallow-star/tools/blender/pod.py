"""Hypersleep pod. Every measure below was solved from photographs (two cameras and forty dimensions fitted to 90 corners, 3 px average miss).
Written in units of half the hull's width; one unit is .61 m. x towards the head, y to the sleeper's left, z up from the underside of the long panels.
Nodes: HULL, INNER (seen only when open), LID with LIDIN, ROT0-3, PAD0-3 on it, BAR (carries the film), KNOB, LCD0-5, VALVE, COL"""
import sys; from kit import *; from kit import _emis; reset()
for n_,h_ in(('pod@w','d9d5ca'),('pod@p','49535f'),('pod@c','1b2742'),('pod@r','e2dccd'),('pod@q','171e2b'),('pod@l0','666666'),('pod@l1','666666'),('pod@l2','333333'),('pod@l3','333333'),('podmesh','101214')): q=mat('PLAIN_'+h_+('_.5')); q.name=n_; MATS.pop('PLAIN_'+h_+('_.5')); MATS[n_]=q # painted later
K=.61; Z0=.143
WHITE,PLATE,CHAN,RAIL='pod@w','pod@p','pod@c','pod@r'; BLK='PLAIN_0b0c0e_.62_0'; BLK2='PLAIN_15171a_.45_0'; ST='steel'; RUB='rubber'
P8=[(-2.167,-.507),(-1.673,-1),(1.836,-1),(2.332,-.501),(2.332,.501),(1.836,1),(-1.673,1),(-2.167,.507)] # the hull seen from above, counter-clockwise
ZS,ZE,ZT,YT=.905,1.004,1.157,.762 # seam, lower edge of the slope, top, where the slope begins
def fixl(p): return p.bm.faces.layers.int.get('fix') or p.bm.faces.layers.int.new('fix')
def rail8(d=0): a,b,w,c=-2.202+d,2.367-d,1.034-d,.14; return[(a,-w+c),(a+c,-w),(b-c,-w),(b,-w+c),(b,w-c),(b-c,w),(a+c,w),(a,w-c)]
def inset(P,d):
    n=len(P); L=[]
    for i in range(n): a,b=V(P[i]),V(P[(i+1)%n]); e=(b-a).normalized(); L.append((a+V((-e.y,e.x))*d,e))
    out=[]
    for i in range(n):
        (p,e),(q,f)=L[i-1],L[i]; k=e.x*f.y-e.y*f.x; t=((q-p).x*f.y-(q-p).y*f.x)/k; out.append(tuple(p+e*t))
    return out
def rounded(P,r,s=4):
    out=[]; n=len(P)
    for i in range(n):
        a,b,c=V(P[i-1]),V(P[i]),V(P[(i+1)%n]); u,v=(a-b).normalized(),(c-b).normalized(); h=u.angle(v)/2; t=r/math.tan(h); m=(u+v).normalized(); o=b+m*(r/math.sin(h)); A_,B_=b+u*t-o,b+v*t-o
        for k in range(s+1): w=A_.lerp(B_,k/s); out.append(tuple(o+w.normalized()*r))
    return out
# ------------------------------------------------------------------ solids that are cut
def solid(pts,name='s',m=WHITE):
    bm=bmesh.new(); [bm.verts.new(p) for p in pts]; r=bmesh.ops.convex_hull(bm,input=bm.verts[:]); bmesh.ops.delete(bm,geom=list({g for g in r['geom_interior']+r['geom_unused'] if isinstance(g,bmesh.types.BMVert)}),context='VERTS'); bmesh.ops.dissolve_limit(bm,angle_limit=rad(.4),verts=bm.verts[:],edges=bm.edges[:]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat(m)); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def prism(P,z0,z1,m=WHITE): return solid([(x,y,z) for x,y in P for z in(z0,z1)],'s',m)
def cyl_(c,r,h,n=48,nrm=None): 
    X=V(nrm).to_track_quat('Z','Y').to_matrix() if nrm else M.Identity(3); return solid([tuple(V(c)+X@V((r*math.cos(a),r*math.sin(a),z))) for a in[i/n*2*pi for i in range(n)] for z in(-h,h)],'c')
def cut(o,L,op='DIFFERENCE'):
    for b in L:
        md=o.modifiers.new('b','BOOLEAN'); md.operation=op; md.solver='EXACT'; md.object=b
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; [bpy.data.objects.remove(b) for b in L]; return o
def edge(o,w=.007,seg=2,ang=28):
    md=o.modifiers.new('v','BEVEL'); md.width=w; md.segments=seg; md.limit_method='ANGLE'; md.angle_limit=rad(ang); md.use_clamp_overlap=True; dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; return o
CUTS=[]
def cutter(xs,xf,side): # everything on one side of the bent joint between lid and head piece: at the long sides it lies at xs, along the flat top at xf
    q=[(xf,-YT),(xf,YT)]; B=side*9; e=(xs-xf)/(1-YT); y=1.4; return[prism([(xf,-YT),(xf,YT),(B,YT),(B,-YT)] ,-1,3)]+[solid([(a,s*b,z) for a,b in((xf,YT-.0),(xf+e*(y-YT),y),(B,y),(B,YT-.0)) for z in(-1,3)]) for s in(-1,1)]
cutter_=lambda xs,xf:cutter(xs,xf,1)
def take(p,o):
    """a cut solid becomes part of an ordinary Part"""
    me=o.data; T=p.stack[-1]; base=[p.mi(m.name) for m in me.materials]; vs=[p.bm.verts.new(T@v.co) for v in me.vertices]; L=p.bm.faces.layers.int.get('fix') or p.bm.faces.layers.int.new('fix')
    for f in me.polygons:
        try: q=p.bm.faces.new([vs[i] for i in f.vertices])
        except ValueError: continue
        q.material_index=base[f.material_index]; q.smooth=True; q[L]=1
    bpy.data.objects.remove(o)
def ring(p,A_,B_,z0,z1,m,top=None,bot=None,inner=None,uvq=None):
    """wall along outline A_, from z0 to z1; its caps reach in to outline B_"""
    n=len(A_); per=0; k=p.mi(m); L=p.bm.faces.layers.int.get('fix') or p.bm.faces.layers.int.new('fix')
    def quad(a,b,c,d,mm,uv=None):
        q=p.bm.faces.new([p.bm.verts.new(p.stack[-1]@V(t)) for t in(a,b,c,d)]); q.material_index=p.mi(mm); q[L]=1
        if uv:
            for l,t in zip(q.loops,uv): l[p.uv].uv=t
        return q
    for i in range(n):
        a,b=A_[i],A_[(i+1)%n]; w=math.dist(a,b); quad((*a,z0),(*b,z0),(*b,z1),(*a,z1),m,uvq and [uvq(per,z0),uvq(per+w,z0),uvq(per+w,z1),uvq(per,z1)]); per+=w
        if B_:
            c,d=B_[i],B_[(i+1)%n]
            if top: quad((*a,z1),(*b,z1),(*d,z1),(*c,z1),top)
            if bot: quad((*b,z0),(*a,z0),(*c,z0),(*d,z0),bot)
            if inner: quad((*d,z0),(*c,z0),(*c,z1),(*d,z1),inner)
def ngon(p,P,z,m,up=True):
    L=fixl(p); q=p.bm.faces.new([p.bm.verts.new(p.stack[-1]@V((*t,z))) for t in(P if up else P[::-1])]); q.material_index=p.mi(m); q[L]=1; return q
def screw(p,c,r=.0085,nrm=(0,0,1),m=ST):
    e=V(nrm).to_track_quat('Z','Y').to_euler(); p.lathe([(r,0),(r,.004),(r*.75,.0065),(0,.0065)],m,8,'z',c,e)
# ================================================================== HULL
H=Part('HULL'); HX=Part('HULLX'); fixl(H); fixl(HX); lo=prism(P8,0,.372)
foot=lambda s,L_,xc: solid([(s*L_,q*.505,z) for q in(-1,1) for z in(-.143,.03)]+[(s*(xc),q*(.505+.232),z) for q in(-1,1) for z in(-.143,.03)]+[(s*(L_-.494),q*.999,z) for q in(-1,1) for z in(.001,.03)])
lo=cut(lo,[foot(-1,2.167,2.167-.232),foot(1,2.332,2.332-.232)],'UNION'); lo=cut(lo,[prism(inset(P8,.092),.10,1)]); take(H,edge(lo,.006))
q_=rounded(inset(P8,.030),.05,4); ring(H,q_,None,.372,.72,'pod@q')
up=cut(prism(P8,.71,ZS),[prism(inset(P8,.092),.5,1.2)]); cut(up,cutter_(1.700,1.917)); take(H,edge(up,.005))
def rails(z0,z2,gap):
    for a,b in((z0,z0+.028),(z2-.028,z2)):
        o=cut(prism(rail8(),a,b,PLATE),[prism(inset(P8,.014),a-.1,b+.1)]+([prism([(-2.6,-.274),(-2.05,-.274),(-2.05,.274),(-2.6,.274)],a-.1,b+.1)] if gap else [])); take(H,edge(o,.004))
    o=cut(prism(rail8(.027),z0+.02,z2-.02,CHAN),[prism(inset(P8,.014),z0-.1,z2+.1)]+([prism([(-2.6,-.274),(-2.05,-.274),(-2.05,.274),(-2.6,.274)],z0-.1,z2+.1)] if gap else [])); take(H,o)
    for s in(-1,1): # the long run between the corner plates: its channel is painted and nearly flush
        o=prism([(-1.592,s*.96),(1.672,s*.96),(1.672,s*1.0365),(-1.592,s*1.0365)],z0+.0115,z2-.0115,CHAN); take(H,edge(o,.0025))
rails(.349,.425,False); rails(.704,.794,True)
# lower half of the block at the foot: in front of the band, its underside falling back towards the hull
take(H,edge(solid([(-2.13,.278,ZS-.006),(-2.13,-.278,ZS-.006),(-2.167,.283,ZS-.006),(-2.167,-.283,ZS-.006),(-2.372,.205,ZS-.006),(-2.372,-.205,ZS-.006),(-2.372,.205,.655),(-2.372,-.205,.655),(-2.13,.278,.545),(-2.13,-.278,.545)]),.006))
for x,z in((-.44,.19),(-.52,.34),(-.515,.255),(-.425,.27),(-.50,.17),(-.06,.05),(-.06,.31),(1.41,.05),(1.41,.31)):
    for s in(-1,1): screw(HX,(x,s*1.0,z),.007,(0,s,0),'darkmetal')
# plates let into the corners: maker's label, grille, load marks
def tag(x,y,rz,w,d,m='pod@l'):
    with HX.at(x,y,.794,0,0,rz): HX.box((0,0,.002),(w,d,.005),'darkmetal',.001,1)
    with H.at(x,y,.794,0,0,rz): q=H.bm.faces.new([H.bm.verts.new(H.stack[-1]@V((a*(w/2-.006),b*(d/2-.005),.0049))) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]); q.material_index=H.mi(m); [setattr(l[H.uv],'uv',t) for l,t in zip(q.loops,((0,0),(1,0),(1,1),(0,1)))]; L=H.bm.faces.layers.int.get('fix'); q[L]=1
tag(-2.028,.866,rad(-135),.17,.035,'pod@l0'); tag(-2.045,-.888,rad(-45),.095,.07,'pod@l1'); tag(2.215,.872,rad(135),.165,.05,'pod@l2'); tag(2.20,-.872,rad(45),.17,.075,'pod@l3')
# ================================================================== the fixed end over the head
def cap8(d=0,x0=1.4):
    """outline of lid and head piece as a list of corner points, d thinner all round"""
    n=V((0,ZT-ZE,1-YT)).normalized(); dz=d; ze=ZE-0; P=inset(P8,d); yt=YT-d*(1-n.z)/n.y if d else YT
    return P,yt
def shellpts(d,z0,xa=-9,xb=9):
    """corner points of the closed upper shape, made d smaller on every side, from z0 up, cut to xa..xb"""
    P,yt=cap8(d); zt=ZT-d; W=1-d; ze=zt-(W-yt)*(ZT-ZE)/(1-YT); f0,f1,h0,h1=P[7],P[6],P[4],P[5] # foot end corner, foot long corner, head end corner, head long corner
    on=lambda a,b,y:a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]); xf,xh=on(f0,f1,yt),on(h0,h1,yt); Q=[]
    for s in(-1,1): Q+=[(f1[0],s*W,z0),(f1[0],s*W,ze),(f0[0],s*f0[1],z0),(f0[0],s*f0[1],zt),(xf,s*yt,zt),(h1[0],s*W,z0),(h1[0],s*W,ze),(h0[0],s*h0[1],z0),(h0[0],s*h0[1],zt),(xh,s*yt,zt)]
    return Q
head=solid(shellpts(0,.71)); cut(head,cutter(1.694,1.911,-1)); cut(head,[solid(shellpts(.045,.3))]); take(H,edge(head,.006))
lip=solid(shellpts(.014,.86)); cut(lip,cutter(1.624,1.841,-1)); cut(lip,cutter(1.74,1.957,1)); cut(lip,[solid(shellpts(.04,.3))]); take(H,edge(lip,.004)) # the thinner edge the lid closes over
D=Part('INNER') # everything that only shows when the lid is away
D.box((1.952,0,1.012),(.012,1.42,.205),'PLAIN_57544d_.34_.8',.003,1); [D.box((1.952-.008,s*.715,1.0),(.03,.012,.23),BLK,.002) for s in(-1,1)]; D.box((1.945,0,.905),(.02,1.42,.012),BLK2,.002)
for s in(-1,1): D.cyl((1.944,s*.742,.99),.034,.012,BLK,20,'x'); D.torus((1.938,s*.742,.99),.035,.005,BLK2,24,6,'x')
# ------------------------------------------------------------------ steel on the head piece: turn-wheel and display in one casting
C=Part('CASE'); cx,cy=2.131,.119; zt=ZT-.002
with C.at(cx,cy,zt):
    C.lathe([(.148,0),(.148,.004),(.143,.008),(.142,.046),(.139,.051),(.110,.0725),(.106,.0735),(.0965,.0725),(.095,.070),(.095,.022),(.088,.018),(0,.018)],ST,64,cap=False)
    for i in range(6): a=(i+.5)/6*2*pi; e=V((math.cos(a)*.58,math.sin(a)*.58,.81)).to_track_quat('Z','Y').to_euler(); C.lathe([(.0065,0),(.0065,.0012),(.004,.0012),(.0035,-.001),(0,-.001)],'darkmetal',10,'z',(math.cos(a)*.125,math.sin(a)*.125,.0615),e)

with C.at(cx,cy,zt): # the display's half: a box with lugs all round where its screws are
    L0,L1=-.125,-.455; mid=(L0+L1)/2; ln=L0-L1; w=.165
    C.box((0,mid,.026),(w,ln,.052),ST,.007,3)
    for x in(-1,1):
        for y in(-.165,-.275,-.392): C.box((x*w/2,y,.022),(.026,.046,.040),ST,.009,3)
    for x in(-.045,.045): C.box((x,L1,.022),(.042,.024,.040),ST,.009,3)
    # raised rim, sunken face
    for x in(-1,1): C.box((x*(w/2-.010),mid-.012,.0545),(.014,ln-.05,.007),ST,.003,2)
    for y in(L0-.026,L1+.013): C.box((0,y,.0545),(w-.012,.014,.007),ST,.003,2)
    C.box((0,mid-.012,.0525),(w-.035,ln-.075,.002),'PLAIN_77797a_.45_.7')
    for x,y in((-1,-.165),(1,-.165),(-1,-.275),(1,-.275),(-1,-.392),(1,-.392),(-.55,L1+.013),(.55,L1+.013)): screw(C,(x*(w/2-.010),y,.0575),.0048,(0,0,1),'PLAIN_17181a_.4_.3')
    LX,LY=.074,.158; C.box((.0,-.315,.0542),(LX+.014,LY+.014,.0016),'PLAIN_1a1c1e_.4')
for i in range(6): # one glass per berth; the game shows the right one
    G_=Part(f'LCD{i}'); G_.bm.faces.layers.int.new('fix')
    with G_.at(cx,cy-.315,zt+.0553,0,0,rad(-90)): q=G_.bm.faces.new([G_.bm.verts.new(G_.stack[-1]@V((a*LY/2,b*LX/2,0))) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]); q.material_index=G_.mi(f'SCR_cryo{i}'); [setattr(l[G_.uv],'uv',t) for l,t in zip(q.loops,((0,0),(1,0),(1,1),(0,1)))]; q[G_.bm.faces.layers.int['fix']]=1
    LCDS=globals().setdefault('LCDS',[]); LCDS.append(G_)
N_=Part('KNOB',origin=(cx,cy,zt)); N_.box((0,0,.050),(.192,.036,.026),ST,.004,3); N_.cyl((0,0,.026),.022,.03,'darkmetal',20)
# ------------------------------------------------------------------ round latches
def flange(p,c,nrm=(0,0,1),r=.159):
    k=r/.159; e=V(nrm).to_track_quat('Z','Y').to_euler(); GS='PLAIN_9ba19f_.36_.7'
    p.lathe([(.159*k,0),(.159*k,.007),(.154*k,.011),(.120*k,.011),(.113*k,.007),(.111*k,.002),(.111*k,-.036)],GS,56,'z',c,e,cap=False); p.lathe([(.111*k,-.036),(0,-.036)],'darkmetal',40,'z',c,e,cap=False)
    T=V(nrm).to_track_quat('Z','Y').to_matrix()
    for i in range(5): a=i/5*2*pi+.5; screw(p,tuple(V(c)+T@V((.137*k*math.cos(a),.137*k*math.sin(a),.0105))),.0095,nrm)
def rotor(name,c,nrm=(0,0,1),k=1.):
    p=Part(name,origin=c,rot=tuple(V(nrm).to_track_quat('Z','Y').to_euler())); GS='PLAIN_8b9190_.36_.75'
    pts=[(.103*k*math.cos(a),.103*k*math.sin(a)) for a in[pi*i/22 for i in range(23)]]; p.poly(pts,'PLAIN_6d7472_.42_.7',.010); 
    for f in p.bm.faces: pass
    bmesh.ops.translate(p.bm,verts=p.bm.verts[:],vec=(0,0,-.026)); p.box((0,0,-.012),(.196*k,.052*k,.026),GS,.006,3); p.cyl((0,0,-.030),.03*k,.012,'darkmetal',20); return p
LAT=[(-1.808,.408),(-1.808,-.408),(1.515,.408),(1.515,-.408)]; ROT=[rotor(f'ROT{i}',(x,y,ZT)) for i,(x,y) in enumerate(LAT)]
for s in(-1,1): flange(HX,(2.332,s*.28,.065),(1,0,0),.15); q=rotor('t',(0,0,0)); q.bm.free()
for s in(-1,1):
    with HX.at(2.332,s*.28,.065,0,pi/2,0): HX.box((0,0,-.012),(.185,.05,.026),'PLAIN_8b9190_.36_.75',.006,3)
# ================================================================== LID
LD=Part('LID'); LX_=Part('LIDX'); NS=V((0,ZT-ZE,1-YT)).normalized() # outward normal of the slope at +y
def slope(xc,y,s): return V((xc,s*y,ZE+(1-y)*(ZT-ZE)/(1-YT)))
def sframe(xc,y,s): # columns: along the pod, down the slope, outward
    n=V((0,s*NS.y,NS.z)); d=V((0,s*NS.z,-NS.y)); return slope(xc,y,s),V((1,0,0)),d,n
def shole(xc,y,s,a,b,deep=.2,a2=None,b2=None):
    o,x,d,n=sframe(xc,y,s); a2,b2=a2 or a,b2 or b; return solid([tuple(o+x*i*a+d*j*b+n*.05) for i in(-1,1) for j in(-1,1)]+[tuple(o+x*i*a2+d*j*b2-n*deep) for i in(-1,1) for j in(-1,1)])
HAN=[(-.790,s,-1) for s in(-1,1)]+[(.955,s,1) for s in(-1,1)]; POC=[(-1.250,s) for s in(-1,1)]+[(1.395,s) for s in(-1,1)]; YH,YP=.882,.884
o=solid(shellpts(0,ZS)); cut(o,cutter(1.617,1.849,1)); cut(o,[solid([p if p[0]<0 else (3.5,p[1],p[2]) for p in shellpts(.062,.4)])])
cut(o,[cyl_((x,y,ZT),.1115,.3) for x,y in LAT]+[shole(x,YH,s,.118,.076) for x,s,_ in HAN]+[shole(x,YP,s,.1425,.092) for x,s in POC]); take(LD,edge(o,.0055))
# the half of the foot block that travels with the lid
take(LD,edge(solid([(-2.13,.283,ZS+.004),(-2.13,-.283,ZS+.004),(-2.167,.287,ZS+.004),(-2.167,-.287,ZS+.004),(-2.372,.205,ZS+.004),(-2.372,-.205,ZS+.004),(-2.372,.205,1.098),(-2.372,-.205,1.098),(-2.13,.262,1.118),(-2.13,-.262,1.118),(-2.19,.252,1.114),(-2.19,-.252,1.114)]),.006))
def pocket(p,xc,y,s,a,b,deep,a2,b2,m):
    O,x,d,n=sframe(xc,y,s); t=[O+x*i*a+d*j*b for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; q=[O+x*i*a2+d*j*b2-n*deep for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; c=O-n*deep*.3
    for k in range(4): face(p,[t[k],t[(k+1)%4],q[(k+1)%4],q[k]],m,c)
    face(p,q,m,c); return O,x,d,n
def face(p,P,m,to):
    L=fixl(p); f=p.bm.faces.new([p.bm.verts.new(p.stack[-1]@V(v)) for v in P]); f.material_index=p.mi(m); f.normal_update(); f[L]=1
    if f.normal.dot(p.stack[-1]@V(to)-f.calc_center_median())<0: f.normal_flip()
    for l in f.loops: c=l.vert.co; l[p.uv].uv=(c.x+c.y*.3,c.z+c.y*.7)
def onslope(p,O,x,d,n): return p_at(p,M(((x.x,d.x,n.x,O.x),(x.y,d.y,n.y,O.y),(x.z,d.z,n.z,O.z),(0,0,0,1))))
class p_at:
    def __init__(s,p,X): s.p,s.X=p,X
    def __enter__(s): s.p.stack.append(s.p.stack[-1]@s.X)
    def __exit__(s,*a): s.p.stack.pop()
PADS=[]
for x,s in POC:
    O,ex,d,n=pocket(LD,x,YP,s,.1425,.092,.072,.112,.070,WHITE)
    with onslope(LX_,O-n*.070,ex*s,d,n): # a toothed contact strip lies on the pocket's floor
        LX_.box((0,0,.004),(.110,.132,.009),BLK2,.002,1); [LX_.box((-.004,-.054+i*.018,.0095),(.084,.0085,.004),'PLAIN_9da09e_.4_.3',.001,1) for i in range(7)]; LX_.box((.049,0,.0095),(.006,.122,.003),'PLAIN_9a9d9c_.4_.5')
for i,(x,s,e) in enumerate(HAN):
    O,ex,d,n=pocket(LX_,x,YH,s,.118,.076,.060,.106,.066,'PLAIN_3b3e3f_.5_.5'); GS='PLAIN_a3a9a7_.36_.65'
    with onslope(LX_,O,ex*s,d,n):
        for q in(-1,1): LX_.box((q*.128,0,.003),(.026,.190,.012),GS,.0045,3); LX_.box((0,q*.085,.003),(.250,.022,.012),GS,.0045,3)
    P=Part(f'PAD{i}',origin=tuple(O+ex*e*.112-n*.004)); X=M(((ex.x*s*1.,d.x,n.x),(ex.y*s,d.y,n.y),(ex.z*s,d.z,n.z))); P.rot=tuple(X.to_euler()); k=-e*s # local x runs along the pod, mirrored on the far side; the pad reaches from its hinge towards the middle
    w_=.165 if x<0 else .118; P.box((k*(w_/2+.003),0,-.004),(w_,.140,.009),GS,.003,2); P.box((k*w_,0,-.012),(.007,.136,.020),GS,.002,2); P.cyl((0,0,-.008),.006,.142,'darkmetal',12,'y'); PADS.append(P)
for x,y in LAT: flange(LX_,(x,y,ZT))
# connectors and toggles on the block
with LX_.at(-2.262,0,1.1085,0,rad(-4.7),0):
    cp=[(-.062,-.225),(.060,-.245),(.068,-.235),(.068,.235),(.060,.245),(-.062,.225),(-.070,.212),(-.070,-.212)]; LX_.poly(cp,'PLAIN_8f9189_.4_.7',.007); r=random.Random(4)
    for y,x in((-.215,-.05),(-.215,.05),(.215,-.05),(.215,.05),(0,-.058),(0,.058),(-.11,.058),(.11,.058),(.11,-.058),(-.11,-.058)): screw(LX_,(x,y,.007),.009)
    for y,x,k in((-.172,.018,0),(-.172,-.028,1),(-.118,.012,2),(-.065,-.02,0),(-.062,.030,1),(-.010,.010,3),(.045,-.022,1),(.045,.026,0),(.100,.004,2),(.158,.020,1),(.160,-.026,0)):
        if k==0: LX_.lathe([(.020,0),(.020,.012),(.016,.015),(.013,.015),(.012,.006),(0,.006)],ST,20,'z',(x,y,.007)); LX_.cyl((x,y,.0155),.004,.012,'PLAIN_b89a4a_.35_.8',8)
        if k==1: LX_.cyl((x,y,.012),.010,.012,'darkmetal',6); LX_.tube([(x,y,.014),(x+.010,y+.014,.025)],.0042,ST,10); LX_.lathe([(0,0),(.006,.002),(.006,.006),(0,.009)],ST,10,'z',(x+.010,y+.014,.021))
        if k==2: LX_.box((x,y,.016),(.050,.036,.019),'PLAIN_55594f_.45_.5',.004,2); [LX_.cyl((x-.014+.014*j,y,.0265),.0045,.004,ST,10) for j in range(3)]
        if k==3: LX_.box((x,y,.013),(.066,.052,.013),ST,.003,2); LX_.lathe([(.018,0),(.018,.008),(.014,.011),(.010,.011),(.010,.004),(0,.004)],BLK2,18,'z',(x,y,.0195))
# ------------------------------------------------------------------ what the sleeper sees when the lid is shut
LI=Part('LIDIN'); q8=shellpts(.078,.912); PADM='quilt#37455c'; x1=1.80; zf=ZT-.078; hf=len(q8)//2
for s in(-1,1):
    f1l,f1e,f0l,f0t,ft,h1l,h1e,h0l,h0t,ht=[V(q) for q in(q8[:hf] if s<0 else q8[hf:])]; xe=x1-.24; mid=(0,0,.3); e=V((xe,f1e.y,f1e.z)); t=V((x1,ft.y,zf)); yf=abs(ft.y); xft,xf0,yf0=ft.x,f0t.x,abs(f0t.y); yle,zle=abs(f1e.y),f1e.z
    face(LI,[f1e,e,t,ft],PADM,mid); face(LI,[f1l,(xe,f1l.y,f1l.z),e,f1e],BLK2,mid); face(LI,[f0l,f1l,f1e,ft,f0t],BLK2,mid)
face(LI,[(xf0,-yf0,zf),(xft,-yf,zf),(x1,-yf,zf),(x1,yf,zf),(xft,yf,zf),(xf0,yf0,zf)],PADM,(0,0,.3)); face(LI,[(xf0,-yf0,.912),(xf0,yf0,.912),(xf0,yf0,zf),(xf0,-yf0,zf)],BLK2,(0,0,.3))
def rib(p,x,w,m=RAIL,t=.012,drop=.012):
    z=zf-drop; pr=[(-yle+.006,zle-drop),(-yf+.01,z),(yf-.01,z),(yle-.006,zle-drop)]
    for (a,za),(b,zb) in zip(pr,pr[1:]):
        L=math.hypot(b-a,zb-za); p.box((x,(a+b)/2,(za+zb)/2),(w,L+.006,t),m,.003,2,rot=(math.atan2(zb-za,b-a),0,0))
for x in(-1.15,-.18,.60,1.62): rib(LI,x,.085)
for x in(-.655,.21): LI.box((x,0,zf-.006),(.016,1.36,.010),BLK2,.003,1)
for x,y in LAT:
    if x>0: LI.lathe([(.135,0),(.135,-.014),(.125,-.020),(.050,-.020),(.045,-.030),(0,-.030)],'PLAIN_7d8483_.4_.7',36,'z',(x-.0,y,zf))
LI.box((1.12,0,zf-.010),(.24,.30,.018),RAIL,.006,3); LI.box((1.12,0,zf-.020),(.20,.255,.006),BLK2,.003,1); [LI.box((1.04+.0133*j,-.075,zf-.0235),(.006,.085,.003),'PLAIN_2c2f33_.5_.3') for j in range(13)] # vent
LI.lathe([(.050,0),(.050,-.010),(.044,-.014),(.038,-.014)],ST,30,'z',(1.12,.072,zf-.022),cap=False)
LI.tube([(.30,.36,zf-.008),(.30,.36,zf-.045),(.30,.50,zf-.045),(.30,.50,zf-.008)],.010,'PLAIN_a8281c_.4_0',12,smoothn=4); [LI.cyl((.30,y,zf-.006),.022,.012,ST,18) for y in(.36,.50)]
NT=Part('NIGHT'); NT.lathe([(.037,0),(.030,-.004),(0,-.006)],'EMIT_ffb868_3',30,'z',(1.12,.072,zf-.030))
# ================================================================== INSIDE
T8=inset(P8,.097); TF=inset(P8,.13)
for i in range(8):
    a,b=T8[i],T8[(i+1)%8]; c,d=TF[i],TF[(i+1)%8]; n=max(1,int(math.dist(a,b)/.5))
    for k in range(n):
        u0,u1=k/n,(k+1)/n; q=lambda A_,B_,u:(A_[0]+(B_[0]-A_[0])*u,A_[1]+(B_[1]-A_[1])*u)
        for (za,A0,B0),(zb,A1,B1) in(((ZS-.004,a,b),(.62,a,b)),((.62,a,b),(.14,c,d))): face(D,[(*q(A0,B0,u0),za),(*q(A0,B0,u1),za),(*q(A1,B1,u1),zb),(*q(A1,B1,u0),zb)],BLK,(0,0,.6))
face(D,[(*q,.14) for q in TF],BLK,(0,0,.6))
MESH='podmesh'
def tray(P,z,h=.045,hole=None,m=BLK2,floor=MESH):
    """black frame with a sunken floor of expanded metal"""
    o=prism(P,z-h,z,m); cut(o,[prism(inset(P,.026),z-h+.012,z+.2)]+(hole or [])); take(D,edge(o,.003,1)); q=inset(P,.026); L=len(q); D.poly(q,floor,0); 
    vs=[v for f in list(D.bm.faces)[-1:] for v in f.verts]
    for v in vs: v.co.z=z-h+.0135
tray([(-1.62,-.905),(.585,-.905),(.585,-.730),(-1.62,-.730)],.80); tray([(.915,-.905),(1.66,-.905),(1.66,-.730),(.915,-.730)],.80) # far side, with a round bite out of the block in its middle
o=prism([(.585,-.905),(.915,-.905),(.915,-.776),(.585,-.776)],.735,.80,BLK2); take(D,edge(cut(o,[cyl_((.75,-.776,.78),.112,.2)]),.003,1)); D.lathe([(.112,.735),(.112,.58)],BLK,30,'z',(.75,-.776,0),a0=pi*.98,a1=2.02*pi,cap=False); D.torus((.75,-.776,.801),.119,.006,BLK2,30,5,'z')
for q in(-1,1): take(D,prism([(.75+q*.165,-.80),(.75+q*.165,-.73),(.75+q*.135,-.776)],.755,.80,BLK2))
tray([(-1.62,.655),(.700,.655),(.700,.905),(-1.62,.905)],.80); tray([(.892,.655),(1.66,.655),(1.66,.905),(.892,.905)],.80); take(D,edge(prism([(.700,.775),(.892,.775),(.892,.905),(.700,.905)],.755,.80,BLK2),.003,1)); D.cyl((.796,.712,.775),.011,.20,RAIL,14,'x')
for s in(-1,1): # corner trays beside the head
    P=[(1.66,.655),(1.80,.655),(2.06,.44),(2.17,.44),(2.17,.50),(1.79,.905),(1.66,.905)]; tray([(1.665,.655),(1.665,.905),(1.80,.905),(2.20,.50),(1.93,.50)][::-1] if s>0 else [(1.665,-.655),(1.665,-.905),(1.80,-.905),(2.20,-.50),(1.93,-.50)],.80)
for y,z in((-.898,.70),(-.892,.63),(.898,.70),(.892,.63)): D.box((-.05,y,z),(3.3,.020,.022),BLK2,.004,2)
for s in(-1,1): # the lid runs on these: a bright strip and a brass one, in lengths
    for k in range(5): x=-1.58+k*.645; D.box((x+.32,s*.902,ZS-.002),(.638,.014,.012),'PLAIN_c8c8c2_.3_.7',.002,1); D.box((x+.32,s*.886,ZS-.006),(.638,.008,.008),'PLAIN_9c7b3c_.35_.8',.001,1)
# bed: white rails, tube frames, black sling laced to them
YR=.480
for s in(-1,1):
    D.box((-.235,s*YR,.722),(2.93,.066,.026),RAIL,.006,3); [D.cyl((x,s*YR,.708),.008,.03,'darkmetal',8) for x in(-1.6,-.9,-.2,.5,1.15)]
    z1,z2,t=.672,.478,.0115; D.tube([(-1.70,s*.475,z1),(1.62,s*.475,z1)],t,ST,14); D.tube([(-1.70,s*.470,z2),(1.62,s*.470,z2)],t,ST,14)
    for x in(-1.68,-1.05,-.38,.12,.60,1.08,1.23,1.60): D.tube([(x,s*.475,z1),(x,s*.470,z2)],t*.9,ST,12)
    for a,b in((-1.05,-.72),(.60,.42),(-.38,-.20),(1.60,1.42)): D.tube([(a,s*.475,z1-.01),(b,s*.471,z2+.01)],t*.6,ST,10)
    for x in(-1.68,-.38,.60,1.60): D.tube([(x,s*.470,z2),(x,s*.52,.15)],t,BLK2,12)
    D.tube([(-1.5,s*.605,.690),(1.02,s*.605,.690)],.014,'PLAIN_a88f78_.25_.85',16); [D.box((x,s*.63,.690),(.03,.06,.03),BLK2,.004,2) for x in(-1.45,-.6,.2,.98)]
def sling(u,v): x=-1.66+3.26*u; y=(v*2-1)*.462; e=y/.462; return(x,y,.478-.050*(1-e*e)**.8-.004*math.sin(x*21+y*3)*(1-e*e)+.012*math.exp(-((x-1.52)/.12)**2)*(1-e*e))
D.grid(sling,60,16,'canvas#17191d'); 
for s in(-1,1):
    cord='PLAIN_cfccc2_.8_0'; r=random.Random(7+s)
    for i in range(5): x=-1.30+i*.62+.1*r.random(); k=.24+.12*r.random(); D.tube([(x,s*.470,.492),(x+.02,s*(.46-k*.35),sling((x+1.66)/3.26,.5+s*.5*(.46-k*.35)/.462)[2]+.004),(x+.20,s*(.46-k),sling((x+1.86)/3.26,.5+s*.5*(.46-k)/.462)[2]+.004)],.0026,cord,6,smoothn=4)
# a chain from the far rail, as found
for x in(.905,.36,-.19):
    for i in range(9): D.torus((x+.012*i,-.455+.026*i,.470-.0045*i+.012),.0085,.0022,ST,10,5,'z' if i%2 else 'x')
D.box((1.36,0,.458),(.34,.44,.05),'canvas#101215',.022,4); D.grid(lambda u,v:(1.19+.34*u,-.21+.42*v,.486+.030*abs(2*v-1)**2+.012*math.sin(u*pi)),10,12,'canvas#1b1e23') # pillow
# steel clevis and the bearing that was left on the far rail
AG='PLAIN_aeb1b0_.36_.6'; D.box((.93,-.585,.715),(.15,.10,.035),AG,.008,2); D.poly([(.865,-.640),(.965,-.645),(1.005,-.590),(.975,-.535),(.875,-.530),(.845,-.585)],AG,.055); D.lathe([(.034,0),(.034,.012),(.026,.018),(.018,.018),(.017,.004),(0,.004)],AG,26,'z',(.925,-.588,.787)); D.box((.95,-.448,.690),(.17,.030,.050),AG,.005,2); [screw(D,(.89+.04*i,-.431,.700),.007,(0,1,0),'darkmetal') for i in range(4)]
# cage round the head
for z,t in((.742,.0130),(.560,.0100)): D.tube([(1.10,-.475,z),(1.50,-.475,z),(1.70,-.275,z),(1.70,.275,z),(1.50,.475,z),(1.10,.475,z)],t,ST,16,smoothn=5 if 0 else 0)
for x,y in((1.50,-.475),(1.70,-.275),(1.70,0),(1.70,.275),(1.50,.475),(1.30,.475),(1.30,-.475)): D.tube([(x,y,.742),(x,y,.560)],.010,ST,12)
for s in(-1,1): D.tube([(1.58,s*.16,.560),(1.62,s*.17,.66),(1.70,s*.18,.70)],.0062,ST,10,smoothn=4); D.tube([(1.44,s*.33,.52),(1.56,s*.24,.60),(1.64,s*.10,.60),(1.645,0,.60)],.0065,ST,10,smoothn=4)
D.tube([(1.78,.30,.45),(1.86,.22,.66),(1.88,.05,.74),(1.86,-.12,.70),(1.78,-.24,.48)],.011,RUB,12,smoothn=6); D.tube([(1.80,-.40,.30),(1.87,-.46,.55),(1.84,-.60,.70),(1.70,-.66,.60)],.009,RUB,12,smoothn=6)
# ------------------------------------------------------------------ the bar that lays the film
B=Part('BAR'); zb=.985; prb=[(-.905,.812),(-.612,zb),(.612,zb),(.905,.812)]
for (a,za),(b,zb_) in zip(prb,prb[1:]):
    an=math.atan2(zb_-za,b-a); L=math.hypot(b-a,zb_-za); m_=V((0,(a+b)/2,(za+zb_)/2)); B.box(tuple(m_),(.150,L+.012,.014),RAIL,.004,3,rot=(an,0,0)); n=V((0,-math.sin(an),math.cos(an)))
    if abs(an)>.1: B.box(tuple(m_-n*.020),(.120,L*.94,.026),BLK2,.004,2,rot=(an,0,0))
B.box((0,0,zb-.037),(.128,1.14,.058),BLK2,.010,3); B.cyl((-.058,0,zb-.056),.0125,1.02,ST,18,'y'); [B.cyl((-.058,s*.53,zb-.056),.019,.03,BLK2,18,'y') for s in(-1,1)]
for s in(-1,1): B.box((.080,s*.600,zb+.002),(.026,.030,.012),RAIL,.004,2); B.box((0,s*.888,.822),(.170,.060,.040),BLK2,.008,3); B.box((0,s*.470,.795),(.050,.016,.26),BLK2,.004,2); B.box((0,s*.470,.683),(.130,.080,.044),ST,.006,3); [screw(B,(x,s*.470+.022,.705),.006) for x in(-.045,.045)]
# ================================================================== valve, hoses, cables at the foot
tc=V((-2.167+1.673,.507-1,0)).normalized(); nc=V((-1,1,0)).normalized(); fp=lambda s,z,o=0.:tuple(V((-1.673,1,0))+tc*s+nc*o+V((0,0,z)))
VA=Part('VALVE'); FR=M(((tc.x,-nc.x,0,-1.673),(tc.y,-nc.y,0,1),(0,0,1,0),(0,0,0,1))) # local x along the cut face, y into the hull, z up
with p_at(VA,FR):
    AL='PLAIN_b9bcbb_.38_.55'; VA.box((.392,-.030,.046),(.196,.052,.078),AL,.004,2); VA.box((.392,-.0565,.040),(.10,.002,.030),'PLAIN_d8d8d2_.6'); [VA.box((.36+.02*i,-.058,.044-.008*(i%2)),(.014,.001,.004),'PLAIN_3a3c3e_.6') for i in range(5)]; VA.cyl((.315,-.0565,.066),.006,.004,'darkmetal',12,'y'); VA.cyl((.46,-.0565,.066),.006,.004,'darkmetal',12,'y'); VA.box((.392,-.004,.046),(.24,.010,.05),'darkmetal',.002)
    VA.box((.268,-.030,.046),(.052,.056,.082),BLK2,.006,2); VA.box((.222,-.030,.052),(.044,.060,.094),BLK2,.008,3); VA.box((.214,-.030,.118),(.062,.050,.046),BLK2,.008,3); VA.cyl((.172,-.030,.112),.013,.03,BLK2,16,'x',.002); VA.box((.508,-.030,.046),(.040,.050,.070),BLK2,.008,2); VA.cyl((.536,-.030,.046),.015,.022,BLK2,18,'x',.003)
    BR='PLAIN_b0904e_.32_.8'
    for x in(.366,.418): VA.cyl((x,-.030,.098),.0125,.026,BR,6,'z',.002); VA.cyl((x,-.030,.116),.0095,.016,ST,16)
    for x in(.340,.444): VA.lathe([(.014,0),(.017,-.006),(.017,-.074),(.013,-.080),(0,-.080)],BLK2,18,'z',(x,-.030,.006)); [VA.torus((x,-.030,-.012-.010*j),.0172,.0016,BLK,16,4) for j in range(6)]
    VA.cyl((.392,-.030,-.006),.0115,.026,BR,6)
    hb=.0098
    for k,(x,dz) in enumerate(((.366,0),(.418,.012))): VA.tube([(x,-.030,.12),(x+.006,-.034,.17),(x+.045,-.040,.222+dz),(x+.105,-.044,.238+dz),(x+.170,-.046,.205+dz),(.618+k*.014,-.046,.12),(.624+k*.014,-.046,.02),(.585+k*.012,-.046,-.085),(.500,-.048,-.150-k*.014),(.400,-.050,-.172-k*.012),(.30,-.050,-.165-k*.01),(.20,-.045,-.128),(.10,-.04,-.090),(.0,-.03,-.075),(-.10,.03,-.09)],hb,RUB,9,smoothn=5)
    VA.tube([(.392,-.030,-.018),(.390,-.032,-.07),(.370,-.040,-.13),(.345,-.045,-.160)],hb,RUB,8,smoothn=4); VA.tube([(.166,-.030,.112),(.148,-.034,.085),(.158,-.038,.02),(.215,-.042,-.030),(.31,-.046,-.045),(.42,-.062,-.030),(.50,-.064,.03),(.56,-.060,.10),(.606,-.052,.150)],.0052,RUB,6,smoothn=5)
    for (x,z) in((.612,.140),(.50,-.152),(.30,-.168)): VA.box((x,-.047,z),(.012,.036,.040),BLK2,.003,1,rot=(0,.5 if z>0 else 1.4,0))
# the bundle leaves under the long side and lies on the floor
for i,(r_,a) in enumerate(((.021,0),(.017,1.2),(.019,2.5),(.013,3.6),(.015,4.8))): oy,oz=.026*math.cos(a),.022*math.sin(a); VA.tube([(-1.18+oy,.78,-.02+oz),(-1.22+oy,.92,-.035+oz),(-1.31+oy*.8,1.03+oz,-.060+oy*.5),(-1.42+oy,1.085+oz,-.095+oy*.5),(-1.52+oy,1.10+oz,-.125),(-1.60,1.10+oz,-.118+oy*.8),(-1.74,1.10+oz,-.112+oy)],r_*.8,RUB,7,smoothn=5)
for k in range(3): VA.tube([(-1.24+.03*k,.90,-.03),(-1.20-.05*k,1.06+.02*k,-.01-.02*k),(-1.34-.05*k,1.13,-.03+.02*k),(-1.46,1.06,-.06+.03*k),(-1.38+.04*k,1.0,-.085),(-1.28,1.07+.02*k,-.10)],.0052,RUB,6,smoothn=5)
for x,y,z,rz in((-1.27,1.0,-.052,.9),(-1.40,1.075,-.09,.5),(-1.51,1.10,-.118,.1)): VA.torus((x,y,z),.043,.005,BLK2,16,6,'x')
with VA.at(-1.70,1.10,-.143): VA.box((0,0,.032),(.05,.15,.064),'darkmetal',.006,2); VA.box((-.055,0,.030),(.075,.12,.060),BLK2,.008,2); [screw(VA,(0,y_,.064),.006) for y_ in(-.06,.06)]
# ================================================================== what a body bumps into
COLS=[('hull',prism(P8,-.143,.36)),('rail',prism(rail8(),.34,.80)),('top',solid(shellpts(0,.78))),('block',solid([(-2.13,s*.28,z) for s in(-1,1) for z in(.55,1.118)]+[(-2.372,s*.205,z) for s in(-1,1) for z in(.655,1.10)]))]
CO=Part('COL_pod'); [take(CO,o) for _,o in COLS]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'podpaint.py')).read())
