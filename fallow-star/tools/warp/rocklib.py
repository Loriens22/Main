"""Rock, sculpted as a solid: shards that lean, taper and bend, joined, chipped into facets, cracked, layered; then cut out of the grid in three grades and a plain body, with the finest chipping kept in a picture of slopes.
All lengths in metres, z up. Everything is one function of space (distance to the surface, negative inside), so hollows, slopes and shade can be asked of it anywhere."""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
import numpy as np, bpy, kit
from scipy.spatial import cKDTree
from sculpt import ss, noise, components
F=np.float32; pi=math.pi; unit=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')
def smn(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smx(a,b,k): return -smn(-a,-b,k)
class Shard:
    """one splinter of rock: a few-sided pyramid whose axis leans and bends. as_: how much flatter one way than the other, turned by `ro`; pw above 1 sweeps in from a wide foot; top: broken off by a slanting plane (height, slope east, slope north)"""
    def __init__(s,r,c,H,R,n=5,lean=(0,0),bend=0.,bdir=0.,pw=1.,flat=.74,waist=None,round_=.05,as_=.7,ro=None,top=None):
        s.c=np.array(c,float); s.H=H; s.R=R; s.lean=np.array(lean,float); s.bend=bend; s.bd=np.array([math.cos(bdir),math.sin(bdir)]); s.pw=pw; s.w=waist; s.k=round_*R; s.top=top; ro=r.uniform(0,3.14) if ro is None else ro
        a0=r.uniform(0,6.28); s.a=a0+np.arange(n)*2*pi/n+r.normal(0,.20,n); s.r=R*r.uniform(flat,1.10,n)*np.sqrt(np.cos(s.a-ro)**2+(as_*np.sin(s.a-ro))**2); s.t0=r.uniform(-.22,.30,n); s.tw=r.uniform(-.45,.45)
    def axis(s,z): t=np.clip(z/s.H,-.1,1.2); return s.c[0]+s.lean[0]*z+s.bd[0]*s.bend*s.H*t*np.abs(t),s.c[1]+s.lean[1]*z+s.bd[1]*s.bend*s.H*t*np.abs(t)
    def __call__(s,x,y,z):
        ax,ay=s.axis(z); u,v=x-ax,y-ay; t=np.clip(z/s.H,-.06,1.25); tp=np.where(t<1,np.abs(1-np.minimum(t,.9999))**s.pw,-(t-1)*2.5)
        if s.w: tp=tp*(1-s.w[1]*np.exp(-((t-s.w[0])/s.w[2])**2))
        d=None; sl=s.R/s.H*(.7+.9*s.pw*np.abs(1-np.minimum(t,1))**max(s.pw-1,0)); n=1/np.sqrt(1+sl*sl); tw=s.tw*t
        for a,r,q in zip(s.a,s.r,s.t0):
            w=a+tw; e=(u*np.cos(w)+v*np.sin(w)-r*(tp+q*t*(1-t)))*n; d=e if d is None else smx(d,e,s.k)
        if s.top: h,a,b=s.top; d=smx(d,(z+a*u+b*v-h)/math.sqrt(1+a*a+b*b),s.k*1.4)
        return d
class Facets:
    """cells, each with a slope of its own: broken faces. st: how much longer than wide they stand"""
    def __init__(s,seed,size,lo,hi,st=2.4,tilt=(0,0)):
        s.s=size; s.st=st; s.tl=tilt; r=np.random.default_rng(seed); lo=np.array(lo)-size*2; hi=np.array(hi)+size*2; lo[2]/=st; hi[2]/=st; n=int(np.prod((hi-lo)/size)*1.05)+8; s.c=r.uniform(lo,hi,(n,3)); s.g=unit(r.normal(size=(n,3))*[1,1,.75]); s.h=r.uniform(-1,1,n); s.K=cKDTree(s.c)
    def q(s,x,y,z): return np.stack([x+s.tl[0]*z,y+s.tl[1]*z,z/s.st],-1).reshape(-1,3)
    def slope(s,x,y,z):
        p=s.q(x,y,z); _,i=s.K.query(p,workers=2); e=np.einsum('ij,ij->i',p-s.c[i],s.g[i])/s.s+.45*s.h[i]; return np.clip(e,-1.1,1.1).reshape(np.shape(x))
    def edge(s,x,y,z): d,_=s.K.query(s.q(x,y,z),k=2,workers=2); return ((d[:,1]-d[:,0])/s.s).reshape(np.shape(x))
class Rock:
    def __init__(s,name,shards,lo,hi,seed=0,join=.45,facets=((9.,.95,2.4),(3.4,.24,2.2),(1.1,.045,1.8)),crack=(5.2,.40,3.6),lay=(2.3,.035,(.30,.14)),extra=None,hug=None):
        s.n=name; s.S=shards; s.lo=np.array(lo,float); s.hi=np.array(hi,float); s.j=join; s.am=[a for _,a,_ in facets]; s.f=[Facets(seed*17+i,z,lo,hi,st,(.10*math.sin(seed+i),.10*math.cos(seed*2+i))) for i,(z,_,st) in enumerate(facets)]; s.cr=crack and (Facets(seed*17+9,crack[0],lo,hi,crack[2],(.18*math.cos(seed),.18*math.sin(seed))),crack[1]); s.lay=lay; s.sd=seed; s.extra=extra; s.hug=hug
    def base(s,x,y,z):
        d=None
        for q in s.S: e=q(x,y,z); d=e if d is None else smn(d,e,s.j)
        return s.extra(d,x,y,z) if s.extra else d
    def fine(s,d,x,y,z,lv=9):
        for i,(f,a) in enumerate(zip(s.f,s.am)):
            if i<lv: d=d+a*f.slope(x,y,z)
        if s.cr: e=s.cr[0].edge(x,y,z); d=d+s.cr[1]*np.exp(-(e/.055)**2)
        if s.lay: w,a,t=s.lay; q=(z+t[0]*x+t[1]*y)/w+1.5*noise(x,y,z,.09,s.sd); u=q-np.floor(q); d=d+a*(np.minimum(u*3.2,1)*np.minimum((1-u)*1.45,1)*-1.+.5)*(.6+.6*noise(x,y,z,.11,s.sd+3))
        return d+.10*noise(x,y,z,.23,s.sd+2)
    def __call__(s,x,y,z,lv=9): return s.fine(s.base(x,y,z),x,y,z,lv)
    def grid(s,h,lite=False):
        """cut out of a grid with this mesh; lite: without the small chipping, for the far grade and the plain body"""
        from skimage.measure import marching_cubes
        ax=[np.arange(a,b+h*.5,h,dtype=F) for a,b in zip(s.lo,s.hi)]; D=np.empty([len(a) for a in ax],F); band=sum(s.am)+(s.cr[1] if s.cr else 0)+.35+h*2
        for k in range(0,len(ax[2]),12):
            X,Y,Z=np.meshgrid(ax[0],ax[1],ax[2][k:k+12],indexing='ij'); d=s.base(X,Y,Z).astype(F); m=np.abs(d)<band
            if m.any(): d[m]=d[m]+s.am[0]*s.f[0].slope(X[m],Y[m],Z[m]) if lite else s.fine(d[m],X[m],Y[m],Z[m])
            D[:,:,k:k+12]=d
        D[0]=D[-1]=np.maximum(D[0],.01); D[:,0]=np.maximum(D[:,0],.01); D[:,-1]=np.maximum(D[:,-1],.01); D[:,:,-1]=np.maximum(D[:,:,-1],.01)
        v,t,_,_=marching_cubes(D,0.,spacing=(h,h,h)); v=v+s.lo; v,t=components(v,t,1); return v,t
    def grad(s,p,e=.03,lv=9):
        x,y,z=p[:,0],p[:,1],p[:,2]; g=np.stack([s(x+e,y,z,lv)-s(x-e,y,z,lv),s(x,y+e,z,lv)-s(x,y-e,z,lv),s(x,y,z+e,lv)-s(x,y,z-e,lv)],1); return unit(g)
    def shade(s,p,n,R=(.35,.9,2.2,5.5,12.)):
        """how open to the sky a place is, 0..1; the ground at z=0 counts"""
        o=np.zeros(len(p))
        for i,r in enumerate(R):
            for w in (0.,.55):
                q=p+unit(n+np.array([0,0,w]))*r; d=np.minimum(s.base(q[:,0],q[:,1],q[:,2])+ (s.am[0]*.2),q[:,2]+.25); o+=np.clip((r-d)/r,0,1)*(.30 if i<2 else .24)*.5
        return np.clip(1.10-o,.10,1)
def relax(v,t,it=2,k=.5):
    """rounds off the stair of the grid without shrinking"""
    from scipy.sparse import coo_matrix
    n=len(v); e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]); A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr(); A=((A+A.T)>0).astype(np.float64); dg=1/np.maximum(np.asarray(A.sum(1)).ravel(),1)
    for _ in range(it):
        for q in(k,-k*1.04): v=v+q*(A@v*dg[:,None]-v)
    return v
def mesh(name,v,t):
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',np.asarray(v,F).ravel()); me.loops.add(len(t)*3); me.loops.foreach_set('vertex_index',np.asarray(t,np.int32).ravel()); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start',np.arange(len(t),dtype=np.int32)*3); me.update(calc_edges=True); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def pick(o): bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=o; o.select_set(True)
def less(o,name,n):
    """the same shape with n triangles"""
    q=o.copy(); q.data=o.data.copy(); q.name=q.data.name=name; bpy.context.scene.collection.objects.link(q); pick(q); m=q.modifiers.new('d','DECIMATE'); m.ratio=min(1,n/len(q.data.polygons)); m.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d'); q.data.validate(); return q
co=lambda me:(lambda c:(me.vertices.foreach_get('co',c),c.reshape(-1,3).astype(float))[1])(np.empty(len(me.vertices)*3,F))
fa=lambda me:(lambda a:(me.loops.foreach_get('vertex_index',a),a.reshape(-1,3))[1])(np.empty(len(me.loops),np.int32))
def finish(o,rk,lv,mat):
    """normals of the solid itself for the near grade; for the lighter ones soft within a face and sharp across an edge. Shade in the corners' colour (red shade, green how much it faces up, blue a number for the piece)"""
    me=o.data; me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); c=co(me); t=fa(me); fn=np.cross(c[t[:,1]]-c[t[:,0]],c[t[:,2]]-c[t[:,0]]); vn=np.zeros_like(c)
    for k in range(3): np.add.at(vn,t[:,k],fn)
    vn=unit(vn); li=t.ravel()
    if lv>1: n=rk.grad(c,.05,lv); bad=np.sum(n*vn,1)<.35; n[bad]=vn[bad]; n=unit(n*.6+vn*.4); N=n[li]
    else:
        n=vn; u=unit(fn); f=np.repeat(np.arange(len(t)),3); od=np.argsort(li,kind='stable'); st=np.searchsorted(li[od],np.arange(len(c)+1)); N=np.zeros((len(li),3))
        for q in range(len(c)):
            L=od[st[q]:st[q+1]]; 
            if len(L): W=(u[f[L]]@u[f[L]].T)>math.cos(.62); N[L]=W@fn[f[L]]
        N=unit(N)
    me.normals_split_custom_set(N.tolist()); a=rk.shade(c,n); L=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); q=np.ones((len(li),4),F); q[:,0]=a[li]; q[:,1]=ss(.35,.85,N[:,2]); q[:,2]=.5; L.data.foreach_set('color',q.ravel()); me.materials.clear(); me.materials.append(bpy.data.materials.get(mat) or bpy.data.materials.new(mat)); return n,a,N
def unwrap(o,margin=.006,ang=1.15):
    pick(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=ang,island_margin=margin,area_weight=.6,correct_aspect=False,scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=margin,rotate=True); bpy.ops.object.mode_set(mode='OBJECT'); uv=np.empty(len(o.data.loops)*2,F); o.data.uv_layers[0].data.foreach_get('uv',uv); return uv.reshape(-1,2)
def bake(o,rk,n,N,reach=.8):
    """slopes of the fine solid seen from the light mesh: red, green the slope across and along the picture; blue how hollow the place is"""
    me=o.data; c=co(me); t=fa(me); uv=np.empty(len(me.loops)*2,F); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2).astype(float); P=np.zeros((N,N,3)); V=np.zeros((N,N,3)); TT=np.zeros((N,N,3)); BB=np.zeros((N,N,3)); W=np.zeros((N,N),bool)
    for f in range(len(t)):
        a,b,d=uv[f]*N-.5; x0,y0=np.floor(np.minimum(np.minimum(a,b),d)).astype(int)-1; x1,y1=np.ceil(np.maximum(np.maximum(a,b),d)).astype(int)+2; x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,N),min(y1,N); D=(b[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(b[1]-a[1])
        if abs(D)<1e-9 or x1<=x0 or y1<=y0: continue
        X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); w1=((X-a[0])*(d[1]-a[1])-(d[0]-a[0])*(Y-a[1]))/D; w2=((b[0]-a[0])*(Y-a[1])-(X-a[0])*(b[1]-a[1]))/D; w0=1-w1-w2; e=-1.6/max(math.sqrt(abs(D)),1.6); m=(w0>=e)&(w1>=e)&(w2>=e); inn=(w0>=-1e-6)&(w1>=-1e-6)&(w2>=-1e-6); m&=inn|~W[y0:y1,x0:x1]
        if not m.any(): continue
        i=t[f]; B=np.stack([w0[m],w1[m],w2[m]],1); yy,xx=Y[m],X[m]; P[yy,xx]=B@c[i]; q=unit(B@n[i]); V[yy,xx]=q; e1,e2=c[i[1]]-c[i[0]],c[i[2]]-c[i[0]]; u1,u2=(uv[f,1]-uv[f,0]),(uv[f,2]-uv[f,0]); sg=1. if D>0 else -1.
        # the same axes the shader works out from the slope of the picture on the screen
        a_,b_=np.cross(e2,q),np.cross(q,e1); T=(a_*u1[0]+b_*u2[0])*sg; Bt=-(a_*u1[1]+b_*u2[1])*sg; k=1/np.sqrt(np.maximum(np.maximum((T*T).sum(1),(Bt*Bt).sum(1)),1e-20))[:,None]; TT[yy,xx]=T*k; BB[yy,xx]=Bt*k; W[yy,xx]|=inn[m]
    M=np.abs(V).sum(2)>0; p,v,T,Bt=P[M],V[M],TT[M],BB[M]; q=p.copy()
    for _ in range(4): d=rk(q[:,0],q[:,1],q[:,2]); q=q-v*np.clip(d,-reach*.4,reach*.4)[:,None]; o_=np.sum((q-p)*v,1); q=p+v*np.clip(o_,-reach,reach)[:,None]
    e=.03; g=rk.grad(q,e); g2=rk.grad(q,.012); g=unit(g+g2*.7); bad=np.sum(g*v,1)<.12; g[bad]=unit(g[bad]+v[bad]*1.2); cav=np.zeros(len(q))
    for r in(.10,.30,.9): z=q+g*r; cav+=np.clip((r-rk(z[:,0],z[:,1],z[:,2]))/r,-.6,1)/3
    A=np.stack([T,Bt,v],2); s=np.linalg.solve(A+np.eye(3)*1e-9,g[:,:,None])[:,:,0]; s=unit(s); s[:,2]=np.abs(s[:,2]); I=np.full((N,N,3),.5,F); I[M]=np.stack([s[:,0]*.5+.5,s[:,1]*.5+.5,np.clip(.5+.5*cav,0,1)],1); return grow(I,M)
def grow(I,M):
    """colour runs on past the edge of each island, so that nothing shows at a seam"""
    from scipy.ndimage import distance_transform_edt as E
    i=E(~M,return_indices=True)[1]; return I[tuple(i)][::-1]
