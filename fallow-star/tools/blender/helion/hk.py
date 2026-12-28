"""Big things, built fast. Same contract as kit.py (material names, export, bake), but whole sheets, sweeps and thousands of boxes at a time with numpy.
Every sheet has corners of its own, so edges are sharp where two sheets meet; UVs are metres on the surface."""
import sys, os
sys.path.insert(0,os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from kit import *
import kit
A=lambda *a: np.array(a,float)
nrm=lambda a: a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-12)
def Rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def Ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1.,0],[-s,0,c]])
def Rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1.,0,0],[0,c,-s],[0,s,c]])
AUTO=[False] # sheets find out by themselves which side is the open one
class Big:
    """one object; add() takes corners, faces, uv in metres"""
    def __init__(s,name,seed=1): s.name=name; s.v=[]; s.f=[]; s.u=[]; s.m=[]; s.sm=[]; s.n=0; s.mats=[]; s.r=np.random.default_rng(seed); s.T=[(np.eye(3),np.zeros(3))]; s.cols=[]; s.fx=[]
    def mi(s,m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def at(s,p=(0,0,0),R=None):
        class C:
            def __enter__(c): q,t=s.T[-1]; r=np.eye(3) if R is None else R; s.T.append((q@r,q@np.asarray(p,float)+t)); return s
            def __exit__(c,*a): s.T.pop()
        return C()
    def add(s,v,f,uv,m,smooth=False,fix=1):
        v=np.asarray(v,float).reshape(-1,3); q,t=s.T[-1]; v=v@q.T+t; f=np.asarray(f,int); s.v.append(v); s.f.append(f+s.n); s.u.append(np.asarray(uv,float).reshape(-1,2)); s.m.append(np.full(len(f),s.mi(m))); s.sm.append(np.full(len(f),smooth)); s.fx.append(np.full(len(f),fix)); s.n+=len(v)
    # ---- sheets
    def sheet(s,P,m,uv=None,smooth=True,flip=False,closed=False,away=None,to=None,fix=None):
        """P [nu,nv,3]; the front is where u cross v points"""
        P=np.asarray(P,float); nu,nv=P.shape[:2]
        if uv is None:
            a=np.concatenate([np.zeros((1,nv)),np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=-1),0)]); b=np.concatenate([np.zeros((nu,1)),np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=-1),1)],1); uv=np.stack([a.mean(1,keepdims=True)*np.ones((1,nv)),b.mean(0,keepdims=True)*np.ones((nu,1))],-1)
        i=np.arange(nu*nv).reshape(nu,nv); q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
        k=(0 if AUTO[0] else 1) if fix is None else fix
        if away is not None or to is not None: # the side it is meant to be seen from: away from a point inside, or towards one in front
            r=np.asarray(away if to is None else to,float); F=P.reshape(-1,3)[q]; n=np.cross(F[:,2]-F[:,0],F[:,3]-F[:,1]); flip=((n*(F.mean(1)-r)).sum()>0)!=(to is None); k=1
        if flip: q=q[:,::-1]
        s.add(P.reshape(-1,3),q,uv,m,smooth,k)
    def sweep(s,prof,O,N,H,m,flip=False,mats=None,round_=False,closed=False,u0=0.,cap=None,low=False,away=None,to=None):
        """prof [(n,h)] carried along O [k,3] with side N and up H; every straight piece of the outline is a sheet of its own unless round_"""
        prof=np.asarray(prof,float); 
        if closed: prof=np.vstack([prof,prof[:1]])
        O,N,H=(np.asarray(a,float) for a in (O,N,H)); L=u0+np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))]); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(prof,axis=0),axis=1))])
        P=O[:,None]+N[:,None]*prof[None,:,0:1]+H[:,None]*prof[None,:,1:2]; U=np.stack(np.broadcast_arrays(L[:,None],l[None]),-1)
        fx=None
        if low: # a solid outline: whichever way it was drawn, its lowest side looks down
            j=int(np.argmin(prof[:-1,1]+prof[1:,1])); q=P[0:2,j:j+2]; nn=np.cross(q[1,1]-q[0,0],q[0,1]-q[1,0]); flip=nn@H[0]>0; fx=1
        if round_: s.sheet(P,m,U,True,flip,away=away,to=to,fix=fx)
        else:
            for j in range(len(prof)-1): s.sheet(P[:,j:j+2],mats[j] if mats else m,U[:,j:j+2],len(O)>6,flip,away=away,to=to,fix=fx)
        if cap:
            for e in (0,-1): c=P[e][:-1] if closed else P[e]; k=len(c); s.add(c,[list(range(k)) if (e==0)!=flip else list(range(k))[::-1]],prof[:k],cap)
    def ext(s,prof,x0,x1,m,**k): """an outline (n,h) pulled along x"""; O=np.array([[x0,0,0],[x1,0,0.]]); s.sweep(prof,O,np.tile(A(0,-1,0),(2,1)),np.tile(A(0,0,1),(2,1)),m,**k)
    # ---- many boxes at once: middles, sizes, 3x3 axes (columns)
    def boxes(s,c,d,m,R=None,bev=0.,skip=()):
        c=np.asarray(c,float).reshape(-1,3); k=len(c)
        if not k: return
        d=np.broadcast_to(np.asarray(d,float),(k,3)); R=np.broadcast_to(np.eye(3) if R is None else np.asarray(R,float),(k,3,3)); F=[]; b=bev
        for ax,sg in ((0,1),(0,-1),(1,1),(1,-1),(2,1),(2,-1)):
            if (ax,sg) in skip: continue
            u,v=(ax+1)%3,(ax+2)%3; e=np.zeros((4,3)); e[:,ax]=sg; e[:,u]=[-1,1,1,-1]; e[:,v]=[-1,-1,1,1]
            if sg<0: e=e[::-1]
            F.append((e,ax,u,v))
        for e,ax,u,v in F:
            h=d[:,None]/2*e[None]
            if b: q=np.minimum(b,d.min(1)*.4)[:,None]; h[:,:,u]-=e[None,:,u]*q; h[:,:,v]-=e[None,:,v]*q
            P=np.einsum('kij,kaj->kai',R,h)+c[:,None]; uv=np.stack([h[:,:,u]+c[:,None,(0 if ax!=0 else 1)],h[:,:,v]+c[:,None,2 if ax!=2 else 1]],-1); s.add(P,np.arange(k*4).reshape(k,4),uv,m)
        if b: # the slanting strips along the twelve edges, and the little corners
            q=np.minimum(b,d.min(1)*.4)
            for ax in range(3):
                u,v=(ax+1)%3,(ax+2)%3
                for su in(1,-1):
                    for sv in(1,-1):
                        h=np.zeros((k,4,3)); a=d[:,ax]/2-q; h[:,:,ax]=np.stack([-a,a,a,-a],1); h[:,0,u]=h[:,1,u]=su*d[:,u]/2; h[:,2,u]=h[:,3,u]=su*(d[:,u]/2-q); h[:,0,v]=h[:,1,v]=sv*(d[:,v]/2-q); h[:,2,v]=h[:,3,v]=sv*d[:,v]/2
                        if su*sv>0: h=h[:,::-1]
                        P=np.einsum('kij,kaj->kai',R,h)+c[:,None]; s.add(P,np.arange(k*4).reshape(k,4),h[:,:,[ax,u]],m)
            for sx in(1,-1):
                for sy in(1,-1):
                    for sz in(1,-1):
                        g=A(sx,sy,sz); h=np.stack([np.where(np.arange(3)==i,d/2,d/2-q[:,None])*g for i in range(3)],1)
                        if sx*sy*sz<0: h=h[:,::-1]
                        P=np.einsum('kij,kaj->kai',R,h)+c[:,None]; s.add(P,np.arange(k*3).reshape(k,3),h[:,:,:2],m)
    def box(s,c,d,m,R=None,bev=0.,**k): s.boxes([c],[d],m,None if R is None else [R],bev,**k)
    # ---- round things
    def rod(s,a,b,r,m,n=12,r2=None,cap=None,smooth=True,squash=1.,up=None):
        a,b=np.asarray(a,float),np.asarray(b,float); w=nrm(b-a); u=nrm(np.cross(w,A(0,0,1) if abs(w[2])<.9 else A(1,0,0))) if up is None else nrm(np.cross(w,np.asarray(up,float))); v=np.cross(w,u); t=np.linspace(0,2*pi,n+1); c=np.cos(t)[:,None]*u*squash+np.sin(t)[:,None]*v; r2=r if r2 is None else r2; L=np.linalg.norm(b-a)
        P=np.stack([a+c*r,b+c*r2],1); s.sheet(P,m,np.stack(np.broadcast_arrays((t*max(r,r2))[:,None],A(0,L)[None]),-1),smooth,flip=False)
        if cap:
            for q,rr,f in((a,r,1),(b,r2,0)):
                if rr>1e-6: P2=q+c[:-1]*rr; s.add(P2,[list(range(n))[::-1] if f else list(range(n))],np.stack([np.cos(t[:-1]),np.sin(t[:-1])],-1)*rr,cap if isinstance(cap,str) else m)
    def rods(s,a,b,r,m,n=6):
        """many round bars at once"""
        a=np.asarray(a,float).reshape(-1,3); b=np.asarray(b,float).reshape(-1,3); k=len(a)
        if not k: return
        w=b-a; L=np.linalg.norm(w,axis=1); w=nrm(w); h=np.where(np.abs(w[:,2:3])<.9,A(0,0,1)[None],A(1,0,0)[None]); u=nrm(np.cross(w,h)); v=np.cross(w,u); t=np.linspace(0,2*pi,n+1); r=np.broadcast_to(np.asarray(r,float),(k,)); c=(np.cos(t)[None,:,None]*u[:,None]+np.sin(t)[None,:,None]*v[:,None])*r[:,None,None]
        P=np.stack([a[:,None]+c,b[:,None]+c],2).reshape(-1,3); j=np.arange(n); q=np.stack([j*2,(j+1)*2,(j+1)*2+1,j*2+1],-1); f=(q[None]+(np.arange(k)*(n+1)*2)[:,None,None]).reshape(-1,4); uv=np.stack(np.broadcast_arrays((t[None,:,None]*r[:,None,None]),np.stack([L*0,L],1)[:,None,:]),-1); s.add(P,f,uv,m,n>4)
    def lathe(s,prof,m,n=32,c=(0,0,0),R=None,a0=0.,a1=2*pi,sharp=True,mats=None,flip=False):
        """prof [(r,z)] turned round z"""
        prof=np.asarray(prof,float); t=np.linspace(a0,a1,n+1); P=np.stack([np.cos(t)[:,None]*prof[None,:,0],np.sin(t)[:,None]*prof[None,:,0],np.broadcast_to(prof[None,:,1],(n+1,len(prof)))],-1); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(prof,axis=0),axis=1))]); r=np.maximum(prof[:,0].max(),.01); U=np.stack(np.broadcast_arrays((t*r)[:,None],l[None]),-1)
        with s.at(c,R):
            if sharp:
                for j in range(len(prof)-1): s.sheet(P[:,j:j+2],mats[j] if mats else m,U[:,j:j+2],True,flip)
            else: s.sheet(P,m,U,True,flip)
    def disc(s,c,r,m,n=32,R=None,r0=0.): s.lathe([(r0,0),(r,0)],m,n,c,R,flip=True)
    def poly(s,P,m,flip=False,uv=None): P=np.asarray(P,float); s.add(P,[list(range(len(P)))[::-1] if flip else list(range(len(P)))],P[:,:2] if uv is None else uv,m)
    def prism(s,P2,h0,h1,m,top=None,flip=False,taper=1.,bottom=True):
        """an outline (x,y), counter-clockwise, stood up from z h0 to h1"""
        P2=np.asarray(P2,float); k=len(P2); c=P2.mean(0); Q=c+(P2-c)*taper; a=np.column_stack([P2,np.full(k,h0)]); b=np.column_stack([Q,np.full(k,h1)]); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(np.vstack([P2,P2[:1]]),axis=0),axis=1))])
        for i in range(k): j=(i+1)%k; s.add([a[i],a[j],b[j],b[i]],[[0,1,2,3]],[(L[i],h0),(L[i+1],h0),(L[i+1],h1),(L[i],h1)],m)
        s.poly(b,top or m)
        if bottom: s.poly(a,m,True)
    # ---- editing, and what one can stand on
    def cut(s,keep):
        """drops every face whose middle keep(centres) says no to"""
        V=np.vstack(s.v)
        for i,f in enumerate(s.f): s.f[i]=f[keep(V[f].mean(1))]
        k=[i for i,f in enumerate(s.f) if len(f)]; s.f=[s.f[i] for i in k]; s.m=[s.m[i][:1].repeat(len(s.f[j])) for j,i in enumerate(k)]; s.sm=[s.sm[i][:1].repeat(len(s.f[j])) for j,i in enumerate(k)]; s.fx=[s.fx[i][:1].repeat(len(s.f[j])) for j,i in enumerate(k)]
    def col(s,c,d,R=None): s.cols.append((s.T[-1][0]@(np.eye(3) if R is None else np.asarray(R,float)),s.T[-1][0]@np.asarray(c,float)+s.T[-1][1],np.asarray(d,float)))
    def solid(s,c,d,m,R=None,bev=0.,**k): s.box(c,d,m,R,bev,**k); s.col(c,d,R)
    def ramp(s,a,b,w,t=.3):
        """a slope to walk on from a to b (middle of the upper side)"""
        a,b=np.asarray(a,float),np.asarray(b,float); u=nrm(b-a); v=nrm(np.cross(A(0,0,1),u)); n=np.cross(u,v); s.col((a+b)/2-n*t/2,(np.linalg.norm(b-a)+.02,w,t),np.stack([u,v,n],1))
    def cbuild(s,name=None):
        """the collision shape as an object of its own"""
        if not s.cols: return None
        c=Big('COL_'+(name or s.name)); 
        for R,p,d in s.cols: c.boxes([p],[d],'PLAIN_ff00ff_.5',R=[R])
        s.cols=[]; o=c.build(); o.hide_render=True; return o
    # ---- done
    def build(s,parent=None):
        me=bpy.data.meshes.new(s.name); V_=np.vstack(s.v) if s.v else np.zeros((0,3)); n3=[]; loops=[]; st=[]; tot=0; U=np.vstack(s.u) if s.u else np.zeros((0,2)); mi=[]; sm=[]
        for f,m,q in zip(s.f,s.m,s.sm):
            k=f.shape[1]; loops.append(f.reshape(-1)); st.append(tot+np.arange(len(f))*k); n3.append(np.full(len(f),k)); tot+=len(f)*k; mi.append(m); sm.append(q)
        L=np.concatenate(loops).astype(np.int32); S=np.concatenate(st).astype(np.int32); N3=np.concatenate(n3).astype(np.int32)
        me.vertices.add(len(V_)); me.vertices.foreach_set('co',V_.astype(np.float32).reshape(-1)); me.loops.add(len(L)); me.loops.foreach_set('vertex_index',L); me.polygons.add(len(S)); me.polygons.foreach_set('loop_start',S); me.polygons.foreach_set('loop_total',N3)
        for m in s.mats: me.materials.append(kit.mat(m))
        me.polygons.foreach_set('material_index',np.concatenate(mi).astype(np.int32)); me.polygons.foreach_set('use_smooth',np.concatenate(sm).astype(bool)); me.update(calc_edges=True); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',U[L].astype(np.float32).reshape(-1)); a=me.attributes.new('fix','INT','FACE'); a.data.foreach_set('value',np.concatenate(s.fx).astype(np.int32)); me.validate(); o=bpy.data.objects.new(s.name,me); bpy.context.collection.objects.link(o); o.parent=parent; t=int((N3-2).sum()); print(s.name,t,'tris',flush=True); return o
def hexes(w,h,a,seed=0):
    """middles of a honeycomb of cells a across, filling w by h round zero"""
    o=[]; dx=a; dy=a*math.sqrt(3)/2; ny=int(h/dy/2)+1; nx=int(w/dx/2)+1
    for j in range(-ny,ny+1):
        for i in range(-nx,nx+1):
            x=(i+.5*(j%2))*dx; y=j*dy
            if abs(x)<w/2-a*.52 and abs(y)<h/2-a*.58: o.append((x,y))
    return np.array(o).reshape(-1,2)
def bosses(b,C,ux,uy,w,a,h,m,k=.78,top=None):
    """raised six-sided plates: middles C [n,3] on a plane with axes ux, uy and outward w"""
    C=np.asarray(C,float).reshape(-1,3); n=len(C); t=np.arange(6)*pi/3+pi/6; r=a/math.sqrt(3); e=np.cos(t)[:,None]*np.asarray(ux)+np.sin(t)[:,None]*np.asarray(uy); lo=C[:,None]+e[None]*r*.94; hi=C[:,None]+e[None]*r*k+np.asarray(w)*h; j=np.arange(6); q=np.stack([j,(j+1)%6,(j+1)%6+6,j+6],-1); P=np.concatenate([lo,hi],1).reshape(-1,3); f=(q[None]+(np.arange(n)*12)[:,None,None]).reshape(-1,4); uv=np.tile(np.concatenate([np.stack([np.cos(t),np.sin(t)],-1)*r]*2),(n,1)); b.add(P,f,uv,m); g=(np.arange(6)[None]+(np.arange(n)*12+6)[:,None]); b.add(P,g,uv,top or m)
