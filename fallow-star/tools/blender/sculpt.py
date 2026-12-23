"""Implicit sculpting: signed distance fields -> marching cubes -> decimated mesh with field normals.
Used for people (head, hands, garment, boots). Coordinates: x right, y forward, z up, metres."""
import numpy as np, math
F=np.float32
def P3(x,y,z): return np.array((x,y,z),F)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*h*k/6
def smax(a,b,k): return -smin(-a,-b,k)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def ell(x,y,z,c,r):
    u,v,w=(x-c[0])/r[0],(y-c[1])/r[1],(z-c[2])/r[2]; k0=np.sqrt(u*u+v*v+w*w); k1=np.sqrt((u/r[0])**2+(v/r[1])**2+(w/r[2])**2)+1e-9; return k0*(k0-1)/k1
def rc(x,y,z,a,b,ra,rb):
    """capsule with linearly changing radius"""
    d=(b[0]-a[0],b[1]-a[1],b[2]-a[2]); L=d[0]**2+d[1]**2+d[2]**2; px,py,pz=x-a[0],y-a[1],z-a[2]; t=np.clip((px*d[0]+py*d[1]+pz*d[2])/L,0,1); return np.sqrt((px-d[0]*t)**2+(py-d[1]*t)**2+(pz-d[2]*t)**2)-(ra+(rb-ra)*t)
def seg(x,y,z,a,b):
    d=(b[0]-a[0],b[1]-a[1],b[2]-a[2]); L=d[0]**2+d[1]**2+d[2]**2; px,py,pz=x-a[0],y-a[1],z-a[2]; t=(px*d[0]+py*d[1]+pz*d[2])/L; return t,math.sqrt(L)
_N={}
def noise(x,y,z,f,seed=0):
    """smooth lattice noise, about -1..1"""
    from scipy.ndimage import map_coordinates
    if seed not in _N: _N[seed]=np.random.default_rng(seed).uniform(-1,1,(24,24,24)).astype(F)
    q=[np.asarray(a,F)*f+100 for a in(x,y,z)]; w=[np.floor(a) for a in q]; q=[b+(a-b)*(a-b)*(3-2*(a-b)) for a,b in zip(q,w)]
    return map_coordinates(_N[seed],[a%24 for a in q],order=1,mode='grid-wrap',output=F)
def march(f,lo,hi,h,mirror=False):
    """f(x,y,z)->distance ; returns verts, tris. mirror: evaluate x>=0 only"""
    from skimage.measure import marching_cubes
    ax=[np.arange(a,b+h*.5,h,dtype=F) for a,b in zip(lo,hi)]
    if mirror: ax[0]=np.arange(0,hi[0]+h*.5,h,dtype=F)
    out=[]; n=max(1,int(len(ax[0])*len(ax[1])*len(ax[2])/3e6)); 
    for part in np.array_split(ax[2],n): X,Y,Z=np.meshgrid(ax[0],ax[1],part,indexing='ij'); out.append(f(X,Y,Z).astype(F))
    D=np.concatenate(out,2); x0=ax[0][0]
    if mirror: D=np.concatenate([D[:0:-1],D],0); x0=-ax[0][-1]
    v,t,_,_=marching_cubes(D,0.,spacing=(h,h,h)); v=v+np.array((x0,ax[1][0],ax[2][0])); return v,t
def normals(f,v,e=6e-4):
    x,y,z=[v[:,i].astype(np.float64) for i in range(3)]; g=np.stack([f(x+e,y,z)-f(x-e,y,z),f(x,y+e,z)-f(x,y-e,z),f(x,y,z+e)-f(x,y,z-e)],1).astype(np.float64); n=np.linalg.norm(g,axis=1,keepdims=True); return g/np.maximum(n,1e-9)
def components(v,t,keep=1):
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
    n=len(v); e=np.concatenate([t[:,:2],t[:,1:]]); k,l=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),False); c=np.bincount(l); top=np.argsort(-c)[:keep]; m=np.isin(l,top); r=np.cumsum(m)-1; return v[m],r[t[m[t[:,0]]]]
def to_mesh(name,v,t,tris,nf=None,cuts=()):
    """decimate to a triangle budget then take normals from the field"""
    import bpy
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(F).ravel()); me.loops.add(len(t)*3); me.loops.foreach_set('vertex_index',t.astype(np.int32).ravel()); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start',np.arange(len(t),dtype=np.int32)*3); me.update(calc_edges=True); me.validate()
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); md=o.modifiers.new('d','DECIMATE'); md.ratio=min(1,tris/len(t))
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.modifier_apply(modifier='d'); me=o.data; o.vertex_groups.clear()
    if cuts: # clean material borders
        import bmesh
        bm=bmesh.new(); bm.from_mesh(me)
        for p,n in cuts: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p,plane_no=n,dist=1e-5)
        bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    if nf: c=co(me); me['fn']=1; me.normals_split_custom_set_from_vertices(normals(nf,c).tolist())
    return o
def co(me): c=np.empty(len(me.vertices)*3,F); me.vertices.foreach_get('co',c); return c.reshape(-1,3)
def faces(me): n=len(me.polygons); a=np.empty(n*3,np.int32); me.loops.foreach_get('vertex_index',a); return a.reshape(-1,3)
def dress(o,mats,idx,uv):
    """mats: names, idx: material per face, uv: (nf,3,2)"""
    from kit import mat
    me=o.data
    for m in mats: me.materials.append(mat(m))
    me.polygons.foreach_set('material_index',idx.astype(np.int32)); l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',uv.astype(F).ravel())
def wrap(u):
    """keep each triangle on one side of the angular seam"""
    a=u[:,:1]; return a+(u-a+math.pi)%(2*math.pi)-math.pi
def project(f,p,off=0.,it=5):
    """walk points onto the iso-surface at distance off"""
    p=np.array(p,np.float64)
    for _ in range(it): n=normals(f,p,1e-3); p-=n*(f(p[:,0],p[:,1],p[:,2])-off)[:,None]
    return p
