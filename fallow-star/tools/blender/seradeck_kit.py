"""What the things of Serenara share: parts that hold their place, rings, a life ring, solids, pictures."""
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
def lifering(p,c,ry=0): 
    p.torus(c,.30,.065,'PLAIN_e8572a_.55_0',36,14,'y'); [p.torus((c[0]+.30*cos(a),c[1],c[2]+.30*sin(a)),.069,.012,WH,14,6,'z' if abs(sin(a))<.5 else 'x') for a in(0,pi/2,pi,3*pi/2)]

def body(n,L):
    bm=bmesh.new(); [bmesh.ops.create_cube(bm,size=1,matrix=t@M.Diagonal((*d,1))) for t,d in L]; me=bpy.data.meshes.new(n); me.materials.append(mat('darkmetal')); bm.to_mesh(me); bm.free(); q=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(q); q.hide_render=True; return q
def finish(own,_p,name):
    """builds all parts. What moves has its solids in its own axes (own: part -> name of the body); everything else goes into one body"""
    S=[]
    for q in ALLP:
        n=q.name; c=list(q.cols); o=q.build()
        if n in own:
            if own[n]: b=body(own[n],c); b.location=o.location
        else: S+=[(M.Translation(o.location)@t,d) for t,d in c]
    if S: body(name,S)
    K_.ALLCOLS.clear(); print('tris',{o.name:sum(len(f.vertices)-2 for f in o.data.polygons) for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('COL')})
def shoot(VIEW,pre,inner=False,sky=(.45,.66,.72)):
    if not arg('shot'): return
    os.makedirs(SCR,exist_ok=True); W_=[a for a in sys.argv if a in VIEW] or list(VIEW)
    for k in W_: e,t,l=VIEW[k][:3]; render(f'{SCR}/{pre}_{k}.jpg',e,t,l,res=(960,540),samples=16,sun=(-.6,.5,.45),sun_e=3.2,sky=sky,sky_e=.9)
