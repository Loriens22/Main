"""The crystals of Nivalith: six-sided columns with six-faced points, exact planes with fine worn edges. nicrys.py -> raw/nicrys.glb.
Each corner carries where it is in its own crystal, in units of that crystal's half width: uv0 = x, y; uv1 = height, height of the point. With that the shader (src/warp/land/nivalmats.ts) follows the light through the real body: the formulas rI and tI below must be the same there.
Corner colours: R shade, G how much it faces up, B clear (1) or milky (0). z up, metres."""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
import numpy as np, bpy, bmesh, kit
from cinder import rot
from sculpt import ss
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'); F=np.float32; pi=math.pi; unit=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
CT,ST=math.cos(math.radians(38.2)),math.sin(math.radians(38.2))
rI=lambda i,h: 1+.13*math.sin(i*2.4+h*7.)
tI=lambda i,h: ST*(h+(i%2)*.30+.18*math.sin(i*3.7+h*11.))
def planes(h):
    P=[]
    for i in range(6): a=i*pi/3; P.append((np.array([math.cos(a),math.sin(a),0]),rI(i,h))); P.append((np.array([math.cos(a)*CT,math.sin(a)*CT,ST]),tI(i,h)))
    return P
def body(h,z0,bev,rings):
    """one crystal in its own units: corners, faces, soft normals. bev: width of the worn edge"""
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2.); S=np.array([3.,3.,(h+3-z0)/2])
    for v in bm.verts: v.co.x*=S[0]; v.co.y*=S[1]; v.co.z=v.co.z*S[2]+(h+3+z0)/2
    for n,d in planes(h):
        g=bm.verts[:]+bm.edges[:]+bm.faces[:]; r=bmesh.ops.bisect_plane(bm,geom=g,plane_co=(n*d).tolist(),plane_no=n.tolist(),clear_outer=True,dist=1e-5); e=[x for x in r['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]
        if e: bmesh.ops.contextual_create(bm,geom=e)
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-3); bmesh.ops.dissolve_limit(bm,angle_limit=.01,verts=bm.verts[:],edges=bm.edges[:]); bm.normal_update()
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if max(v.co.z for v in e.verts)>z0+.01],offset=bev,offset_type='OFFSET',segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z<-.9 or all(v.co.z<z0+.02 for v in f.verts)],context='FACES'); bm.normal_update()
    # corners belong to the widest face they touch: flat faces stay flat, only the worn edge is round
    N={v.index:None for v in bm.verts}; bm.verts.index_update(); nv=np.zeros((len(bm.verts),3))
    big={}
    for f in bm.faces:
        for v in f.verts:
            if v.index not in big or f.calc_area()>big[v.index][0]: big[v.index]=(f.calc_area(),np.array(f.normal))
    sharp=not bev; cn=[]
    for z in rings: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1),dist=1e-4)
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.normal_update(); bm.verts.index_update(); V=np.array([v.co[:] for v in bm.verts]); T=[]; NN=[]
    old=np.array([big[k][1] for k in sorted(big)]) if big else None; keep=len(old)
    PL=[n for n,_ in planes(h)]; PD=[d for _,d in planes(h)]
    def near(p,fn):
        """the plane this corner lies in; between two of them, on a worn edge, the nearer one"""
        e=[(abs(p@n-d)+(0 if fn@n>.2 else 9),k) for k,(n,d) in enumerate(zip(PL,PD))]; return PL[min(e)[1]]
    for f in bm.faces:
        fn=np.array(f.normal); T.append([v.index for v in f.verts]); on=[k for k,n in enumerate(PL) if fn@n>.9995]
        NN+= [PL[on[0]]]*3 if on else [near(V[v.index],fn) for v in f.verts]
    bm.free(); return V,np.array(T),np.array(NN)
class Cluster:
    """crystals: (foot, axis, half width, height, clearness, turned by)"""
    def __init__(s,seed): s.r=np.random.default_rng(seed); s.L=[]
    def add(s,c,ax,R,H,cl=1.): ax=unit(np.array(ax,float)); u=unit(np.cross(ax,[.3,.9,.1])); w=np.cross(ax,u); a=s.r.uniform(0,6.28); X=u*math.cos(a)+w*math.sin(a); M=np.stack([X,np.cross(ax,X),ax],1); s.L.append((np.array(c,float),M,R,max(2.,H/R)+s.r.uniform(-.05,.05),cl))
    def dist(s,p,skip=-1):
        d=np.full(len(p),1e9)
        for k,(c,M,R,h,_) in enumerate(s.L):
            if k==skip: continue
            q=(p-c)@M/R; e=np.full(len(p),-1e9)
            for n,o in planes(h): e=np.maximum(e,q@n-o)
            d=np.minimum(d,np.maximum(e,-q[:,2]-.5)*R)
        return d
    def mesh(s,q,ground=True,axis=2,near=1.):
        V,T,N,U0,U1,C=[],[],[],[],[],[]; b=0; order=np.argsort([-x[2]*x[2]*x[3] for x in s.L]); n=len(order); use=order if q<2 else order[:max(2,int(n*(.45 if q==2 else .55)))]
        for k in use:
            c,M,R,h,cl=s.L[k]; v,t,nn=body(h,-.45,(.055 if R>.04*near else 0) if q==0 else 0,[h*.12,h*.3,h*.6] if q==0 else [h*.25] if q==1 else []); w=v@M.T*R+c; nw=nn@M.T; vn=np.zeros_like(w); np.add.at(vn,t.ravel(),nw); vn=unit(vn); ao=np.ones(len(w))
            if q<3:
                sz=max(R*1.2,.02); 
                for f,g in((.7,.34),(1.8,.28),(4.,.22)):
                    p=w+vn*sz*f; d=s.dist(p,k); d=np.minimum(d,p[:,axis]*(1 if axis==2 else -1)+.0) if ground else d; ao-=np.clip((sz*f-d)/(sz*f),0,1)*g
            ao=np.clip(ao,.12,1); V.append(w); T.append(t+b); b+=len(w); N.append(nw); li=t.ravel(); U0.append(v[li][:,:2]); U1.append(np.stack([v[li][:,2],np.full(len(li),h)],1)); C.append(np.stack([ao[li],ss(.35,.85,nw[:,2]),cl*ss(-.1,.42,v[li][:,2]/h),np.ones(len(li))],1))
        return [np.concatenate(x) for x in(V,T,N,U0,U1,C)]
def fan(seed,n,R,H,spread,lead=1.5,foot=1.,sq=1.):
    """a cluster on the ground: the tallest in the middle, the others lean outwards"""
    c=Cluster(seed); r=c.r
    for i in range(n):
        a=i*2.39996+r.normal()*.35; q=math.sqrt(i/n); tl=spread*q*r.uniform(.55,1.2)+r.normal()*.05; k=(1-.62*q)*r.uniform(.6,1.1) if i else lead; rr=R*(.42+.7*(1-q))*r.uniform(.7,1.15)*(1.25 if i==0 else 1); c.add((foot*q*math.cos(a),foot*q*math.sin(a)*sq,-.1*rr),(math.sin(tl)*math.cos(a),math.sin(tl)*math.sin(a)*sq,math.cos(tl)),rr,H*k,r.uniform(.55,1.))
    return c
def druse_a(): return fan(3,17,1.15,9.2,.95,1.62,3.4)
def druse_b(): return fan(9,20,.62,4.4,1.25,1.25,2.2,.8)
def druse_c(): return fan(15,15,.23,1.45,1.05,1.45,.72)
def druse_d(): return fan(21,18,.055,.30,1.15,1.4,.20)
def lone_a():
    """a single column, fallen against another"""
    c=Cluster(27); c.add((0,0,-.4),(.42,.1,.9),.62,6.4,.95); c.add((1.7,.5,-.3),(-.30,.25,.92),.40,3.3,.8); c.add((-.9,-.4,-.2),(-.5,-.3,.8),.30,1.9,.7); c.add((.5,-1.1,-.2),(.2,-.6,.8),.24,1.4,.7); c.add((2.4,-.5,-.15),(.6,-.3,.7),.2,1.1,.7); return c
def lantern():
    """the Lantern: one perfect column as high as a house of seven floors, and its children"""
    c=fan(33,13,.95,4.6,1.10,0.,4.4); c.L=c.L[1:]; c.add((0,0,-1.),(.035,-.02,1),2.55,20.5,1.); c.add((2.9,1.0,-.6),(.20,.05,.97),1.25,9.0,.95); c.add((-2.6,1.5,-.5),(-.26,.14,.95),.95,6.4,.9); return c
def spray_a():
    c=Cluster(41); r=c.r
    for i in range(30): a=r.uniform(0,6.28); t=abs(r.normal(0,.52)); c.add((.05*math.cos(a),.05*math.sin(a),-.02),(math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)),r.uniform(.010,.026),r.uniform(.45,1.25),.9)
    return c
def crust(seed,W,H,n,R):
    """a geode laid open: a bed of points, side by side. It lies on a slope and looks away from it"""
    c=Cluster(seed); r=c.r; P=[]
    for i in range(n*8):
        if len(P)>=n: break
        x,y=r.uniform(-W,W),r.uniform(-H,H); q=(x/W)**2+(y/H)**2
        if q>1 or any((x-a)**2+(y-b)**2<(R*.80*g)**2 for a,b,g in P): continue
        k=(.45+.75*(1-q))*r.uniform(.6,1.25); P.append((x,y,k)); c.add((x,y,-.15-.5*q),(x/W*.60+r.normal()*.18,y/H*.60+r.normal()*.18,1),R*k,R*k*r.uniform(2.1,3.6),r.uniform(.6,1.))
    return c
def crust_a(): return crust(51,4.4,3.6,46,.80)
def crust_b(): return crust(57,2.3,2.8,34,.48)
K={'druse_a':druse_a,'druse_b':druse_b,'druse_c':druse_c,'druse_d':druse_d,'lone_a':lone_a,'lantern':lantern,'spray_a':spray_a,'crust_a':crust_a,'crust_b':crust_b}
if __name__=='__main__':
    kit.reset(); tot=0; want=[a for a in sys.argv[1:] if a in K] or list(K); mt=bpy.data.materials.new('NICRY'); mc=bpy.data.materials.new('C')
    for n in want:
        c=K[n](); s=[]
        for q in(0,1,2,3):
            V,T,N,U0,U1,C=c.mesh(q); s.append(len(T)); nm=n+('_c' if q==3 else f'_{q}'); me=bpy.data.meshes.new(nm); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(F).ravel()); me.loops.add(len(T)*3); me.loops.foreach_set('vertex_index',T.astype(np.int32).ravel()); me.polygons.add(len(T)); me.polygons.foreach_set('loop_start',np.arange(len(T),dtype=np.int32)*3); me.update(calc_edges=True); o=bpy.data.objects.new(nm,me); bpy.context.scene.collection.objects.link(o)
            if q==3: me.materials.append(mc); continue
            me.polygons.foreach_set('use_smooth',np.ones(len(T),bool)); me.uv_layers.new(name='UVMap').data.foreach_set('uv',U0.astype(F).ravel()); me.uv_layers.new(name='UV2').data.foreach_set('uv',U1.astype(F).ravel()); L=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); L.data.foreach_set('color',C.astype(F).ravel()); me.normals_split_custom_set(N.tolist()); me.materials.append(mt)
        print(n,s,V.min(0).round(1),V.max(0).round(1),flush=True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(ROOT,'raw/nicrys.glb'),export_format='GLB',export_yup=True,export_apply=False,export_texcoords=True,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_materials='EXPORT',export_image_format='NONE'); print(round(os.path.getsize(os.path.join(ROOT,'raw/nicrys.glb'))/1e6,1),'MB')
