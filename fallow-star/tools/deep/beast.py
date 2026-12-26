"""Creature workshop. Bodies are sculpted as implicit solids and turned into meshes in Blender, fins and feelers are swept sheets and tubes, everything is unwrapped, painted in space
(so a pattern never breaks at a seam), rigged with an armature and exported. +Y is ahead, Z is up, metres.
A species file builds a Beast, adds parts, bones and weights, gives a paint function and calls finish()."""
import sys,os,math,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, bpy, bmesh
from mathutils import Vector as V
import kit
from sculpt import smin,smax,ss,ell,rc,march,normals,noise,F
from PIL import Image
from scipy import ndimage as ndi
pi=math.pi; S='/tmp/claude-0/s/694743953794/scratchpad/'; TEX=kit.TEX
def hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],F)
def mix(a,b,t): t=np.asarray(t,F); t=t[...,None] if (np.ndim(a)>1 or np.ndim(b)>=1) and t.ndim>=1 and (np.ndim(a)>t.ndim or np.shape(b)==(3,)) else t; return a+(b-a)*t
def lay(c,col,t): return c+(hx(col)-c)*np.clip(np.asarray(t,F),0,1)[...,None]
def fbm(P,f,seed=0,o=4,gain=.5): 
    s=0; a=1; w=0
    for i in range(o): s=s+a*noise(P[:,0],P[:,1],P[:,2],f*2**i,seed+i); w+=a; a*=gain
    return s/w
def ridged(P,f,seed=0,o=4): 
    s=0; a=1; w=0
    for i in range(o): s=s+a*(1-np.abs(noise(P[:,0],P[:,1],P[:,2],f*2**i,seed+i))*1.6); w+=a; a*=.5
    return np.clip(s/w,0,1)
_TR={}
def cell(P,f,seed=0,jit=1.):
    """cells in space: distance to the nearest and second nearest point (in cells) and the cell's number 0..1"""
    from scipy.spatial import cKDTree
    q=P*f; lo=np.floor(q.min(0)).astype(int)-2; hi=np.ceil(q.max(0)).astype(int)+2; n=hi-lo
    if np.prod(n)>4e6: # only cells near the surface
        k=np.unique(np.floor(q).astype(np.int32),axis=0); o=np.stack(np.meshgrid(*[[-1,0,1]]*3,indexing='ij'),-1).reshape(-1,3); g=np.unique((k[:,None]+o[None]).reshape(-1,3),axis=0)
    else: g=np.stack(np.meshgrid(*[np.arange(a,b) for a,b in zip(lo,hi)],indexing='ij'),-1).reshape(-1,3)
    h=lambda a:(np.abs(np.sin(g@np.array([127.1,311.7,74.7])*a+seed*17.3)*43758.5453)%1); p=g+.5+(np.stack([h(1.),h(1.31),h(1.73)],1)-.5)*jit; d,i=cKDTree(p).query(q,k=2,workers=-1); return d[:,0].astype(F),d[:,1].astype(F),h(2.1)[i[:,0]].astype(F)
def curve(tab,y,k=1):
    """smooth interpolation through (x, value...) rows; returns column k"""
    from scipy.interpolate import PchipInterpolator
    t=np.array(sorted(tab),float); return PchipInterpolator(t[:,0],t[:,k],extrapolate=False)(np.clip(y,t[0,0],t[-1,0])).astype(F)
def body(tab,n=2.2):
    """a body along y. rows: y, half width, height above axis, depth below axis, axis height [, exponent]. Returns f(x,y,z)"""
    lo,hi=min(r[0] for r in tab),max(r[0] for r in tab); Y=np.linspace(lo,hi,600); C=[curve(tab,Y,k) for k in range(1,len(tab[0]))]
    def f(x,y,z):
        g=lambda k:np.interp(y,Y,C[k]).astype(F); w,t,b,c=g(0),g(1),g(2),g(3); e=g(4) if len(C)>4 else n; dz=z-c; h=np.where(dz>0,t,b); w=np.maximum(w,1e-4); h=np.maximum(h,1e-4); q=((np.abs(x)/w)**e+(np.abs(dz)/h)**e)**(1/e); d=(q-1)*np.minimum(w,h)*.85; return np.maximum(np.maximum(d,lo-y),y-hi).astype(F)
    return f
def path(pts,n):
    """Catmull-Rom through points, evenly resampled to n"""
    P=np.array(pts,float); P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(P)-2):
        t=np.linspace(0,1,24,endpoint=False)[:,None]; a,b,c,d=P[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    q=np.vstack(o+[P[-2:-1]]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; return np.stack([np.interp(np.linspace(0,L[-1],n),L,q[:,k]) for k in range(q.shape[1])],1)
def unit(a): return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def vnormals(v,f):
    n=np.zeros_like(v,dtype=float); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); [np.add.at(n,f[:,k],c) for k in range(3)]; return unit(n)
class Beast:
    def __init__(s,name):
        kit.reset(); s.name=name; s.parts=[]; s.pn=[]; s.bones=[]; s.bi={}; s.t0=time.time(); s.dens={}
    # ---- geometry
    def pid(s,n):
        if n not in s.pn: s.pn.append(n)
        return s.pn.index(n)
    def add(s,part,v,f,n=None,st=None,w=None,dens=1.):
        v=np.asarray(v,float); f=np.asarray(f,np.int64); s.dens[part]=dens; s.parts.append(dict(id=s.pid(part),v=v,f=f,n=vnormals(v,f) if n is None else np.asarray(n,float),st=np.zeros((len(v),2)) if st is None else np.asarray(st,float),w=w)); return s.parts[-1]
    def sculpt(s,part,f,lo,hi,h,tris,mirror=False,st=None,w=None,keep=1,dens=1.):
        from sculpt import to_mesh,components,co,faces
        v,t=march(f,lo,hi,h,mirror); v,t=components(v,t,keep); o=to_mesh('sc',v,t[:,::1],tris); V_=co(o.data).astype(float); T=faces(o.data); n=normals(f,V_.astype(F),h*.35); q=np.einsum('ij,ij->i',np.cross(V_[T[:,1]]-V_[T[:,0]],V_[T[:,2]]-V_[T[:,0]]),n[T[:,0]]); 
        if (q<0).mean()>.5: T=T[:,::-1]
        bpy.data.objects.remove(o); return s.add(part,V_,T,n,st(V_) if st else None,w,dens)
    def sheet(s,part,P,th,w=None,dens=1.,st=None):
        """P: (rows, cols, 3); th: thickness, scalar or (rows, cols). A closed skin with a front and a back"""
        P=np.asarray(P,float); a,b=P.shape[:2]; th=np.broadcast_to(np.asarray(th,float),(a,b)); du=np.gradient(P,axis=1); dv=np.gradient(P,axis=0); n=unit(np.cross(du,dv)); q=np.arange(a*b).reshape(a,b); t=np.concatenate([np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[1:,:-1]],-1).reshape(-1,3)]); A=(P+n*th[...,None]/2).reshape(-1,3); B=(P-n*th[...,None]/2).reshape(-1,3); N=n.reshape(-1,3); e=np.concatenate([q[0,:],q[1:,-1],q[-1,-2::-1],q[-2:0:-1,0]]); e2=np.roll(e,-1); k=a*b
        rim=np.concatenate([np.stack([e,e+k,e2+k],1),np.stack([e,e2+k,e2],1)]); u,v_=np.meshgrid(np.linspace(0,1,b),np.linspace(0,1,a)); sv=np.stack([u,v_],-1).reshape(-1,2) if st is None else np.asarray(st).reshape(-1,2); area=np.linalg.norm(np.cross(A[t[:,1]]-A[t[:,0]],A[t[:,2]]-A[t[:,0]]),axis=1); ok=area>1e-12
        return s.add(part,np.vstack([A,B]),np.vstack([t[ok],t[ok][:,::-1]+k,rim[:,::-1]]),np.vstack([N,-N]),np.vstack([sv,sv]),w,dens)
    def tube(s,part,pts,r,k=8,w=None,dens=1.,flat=None,up=None,st0=0.,st1=1.):
        """swept round body along points; r per point; flat: second radius per point"""
        P=np.asarray(pts,float); n=len(P); r=np.broadcast_to(np.asarray(r,float),(n,)); r2=r if flat is None else np.broadcast_to(np.asarray(flat,float),(n,)); T=unit(np.gradient(P,axis=0)); U=np.zeros_like(P); u=np.array(up,float) if up is not None else np.cross(T[0],[0.3,.2,1]) if abs(T[0][2])<.9 else np.cross(T[0],[1,0,.1])
        for i in range(n): u=u-T[i]*u.dot(T[i]); u=u/np.linalg.norm(u); U[i]=u
        W=np.cross(T,U); a=np.linspace(0,2*pi,k,endpoint=False); R=(P[:,None]+U[:,None]*np.cos(a)[None,:,None]*r[:,None,None]+W[:,None]*np.sin(a)[None,:,None]*r2[:,None,None]); q=np.arange(n*k).reshape(n,k); q2=np.roll(q,-1,1); f=np.concatenate([np.stack([q[:-1],q2[:-1],q2[1:]],-1).reshape(-1,3),np.stack([q[:-1],q2[1:],q[1:]],-1).reshape(-1,3)]); v=np.vstack([R.reshape(-1,3),P[:1]-T[:1]*r[0]*.35,P[-1:]+T[-1:]*r[-1]*.6]); c0,c1=n*k,n*k+1; f=np.vstack([f,np.stack([np.full(k,c0),q2[0],q[0]],1),np.stack([np.full(k,c1),q[-1],q2[-1]],1)]); x,y=np.meshgrid(np.arange(k)/k,np.linspace(st0,st1,n)); sv=np.vstack([np.stack([y,x],-1).reshape(-1,2),[[st0,0],[st1,0]]]); f=f[:,::-1] if np.einsum('i,i',np.cross(v[f[0,1]]-v[f[0,0]],v[f[0,2]]-v[f[0,0]]),v[f[0,0]]-P[0])<0 else f
        o=s.add(part,v,f,None,sv,w,dens); o['rad']=float(np.max(np.minimum(r,r2))); return o
    def spike(s,part,a,b,r,bend=(0,0,0),k=6,n=5,w=None,power=.8,dens=1.,flat=1.,up=None):
        """tooth, claw or thorn from a to b"""
        a,b,c=np.array(a,float),np.array(b,float),np.array(bend,float); t=np.linspace(0,1,n+1)[:-1]; t=np.r_[t,.985]; P=a+(b-a)*t[:,None]+c*(4*t*(1-t))[:,None]; R=r*np.maximum((1-t)**power,.03); return s.tube(part,P,R,k,w,dens,flat=R*flat,up=up)
    def ball(s,part,c,r,k=20,n=12,w=None,dens=1.,sq=(1,1,1),ax=None):
        """st: distance from the pole along ax, angle"""
        t=np.linspace(0,pi,n+1); a=np.linspace(0,2*pi,k,endpoint=False); ax=unit(np.array(ax if ax is not None else (0,1,0),float)); u=unit(np.cross(ax,[0,0,1] if abs(ax[2])<.9 else [1,0,0])); v=np.cross(ax,u); D=ax*np.cos(t)[:,None,None]+(u*np.cos(a)[None,:,None]+v*np.sin(a)[None,:,None])*np.sin(t)[:,None,None]; q=np.arange((n+1)*k).reshape(n+1,k); q2=np.roll(q,-1,1); f=np.concatenate([np.stack([q[:-1],q[1:],q2[1:]],-1).reshape(-1,3),np.stack([q[:-1],q2[1:],q2[:-1]],-1).reshape(-1,3)]); P=np.array(c)+D.reshape(-1,3)*r*np.array(sq); ar=np.linalg.norm(np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]),axis=1); f=f[ar>1e-14]; d=np.einsum('ij,ij->i',np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]),P[f[:,0]]-np.array(c)); f=f[:,::-1] if d.mean()<0 else f; x,y=np.meshgrid(np.arange(k)/k,t/pi); o=s.add(part,P,f,unit(D.reshape(-1,3)/np.array(sq)),np.stack([y,x],-1).reshape(-1,2),w,dens); o['rad']=float(np.max(r)); return o
    def mirror(s,frm=0):
        """repeats every part added since index frm on the other side; bone names swap _L and _R"""
        for p in s.parts[frm:]:
            q=dict(p); q['v']=p['v']*[-1,1,1]; q['n']=p['n']*[-1,1,1]; q['f']=p['f'][:,::-1]; w=p['w']
            if callable(w): q['w']=lambda v,w=w:{s.other(k):a for k,a in w(v*[-1,1,1]).items()}
            elif isinstance(w,str): q['w']=s.other(w)
            elif isinstance(w,dict): q['w']={s.other(k):a for k,a in w.items()}
            s.parts.append(q)
    @staticmethod
    def other(n): return n.replace('_L','_#').replace('_R','_L').replace('_#','_R')
    # ---- bones
    def bone(s,name,a,b,parent=None): s.bi[name]=len(s.bones); s.bones.append((name,np.array(a,float),np.array(b,float),parent)); return name
    def chain(s,name,pts,parent=None,both=False):
        P=np.array(pts,float)
        for m in((1,-1) if both else (1,)):
            nm=name if not both else name.replace('_#','_L' if m<0 else '_R'); par=parent if not both or not parent else parent.replace('_#','_L' if m<0 else '_R')
            for i in range(len(P)-1): par=s.bone(f'{nm}_{i:02d}',P[i]*[m,1,1],P[i+1]*[m,1,1],par)
    def along(s,name,soft=.5):
        """weights: smooth hand-over from one bone of a chain to the next"""
        def w(v):
            L=[b for b in s.bones if b[0].rsplit('_',1)[0]==name]; n=len(L); P=np.array([b[1] for b in L]+[L[-1][2]]); best=np.full(len(v),1e18); T=np.zeros(len(v)); 
            for i in range(n):
                d=P[i+1]-P[i]; l=d@d; t=(v-P[i])@d/l; tc=np.clip(t,0 if i else -9,1 if i<n-1 else 9); e=((v-P[i]-d*np.clip(t,0,1)[:,None])**2).sum(1); m=e<best; best[m]=e[m]; T[m]=(i+np.clip(tc,0,1))[m]
            o={}
            for i in range(n): o[L[i][0]]=np.clip(np.minimum((T-(i-soft))/(2*soft) if i else 1,((i+1+soft)-T)/(2*soft) if i<n-1 else 1),0,1)
            z=sum(o.values()); return {k:a/z for k,a in o.items()}
        return w
    def matrix(s,p):
        v=p['v']; W=np.zeros((len(v),len(s.bones))); w=p['w']
        if w is None: W[:,0]=1; return W
        if isinstance(w,str): W[:,s.bi[w]]=1; return W
        if callable(w): w=w(v)
        for k,a in w.items(): W[:,s.bi[k]]+=np.broadcast_to(a,(len(v),))
        q=np.sort(W,1)[:,-4][:,None] if W.shape[1]>4 else 0; W=np.where(W>=q,W,0); return W/np.maximum(W.sum(1,keepdims=True),1e-9)
    # ---- mesh, uv, paint
    def mesh(s):
        off=0; v=[];f=[];n=[];st=[];pi_=[];W=[]
        for p in s.parts: v.append(p['v']); f.append(p['f']+off); n.append(p['n']); st.append(p['st']); pi_.append(np.full(len(p['v']),p['id'])); W.append(s.matrix(p)); off+=len(p['v'])
        s.v,s.f,s.n,s.st,s.id,s.W=[np.concatenate(a) for a in(v,f,n,st,pi_,W)]; s.rad=np.concatenate([np.full(len(p['v']),p.get('rad',9e9)) for p in s.parts]); me=bpy.data.meshes.new(s.name); me.from_pydata(s.v.tolist(),[],s.f.tolist()); me.update(); assert len(me.polygons)==len(s.f); o=s.o=bpy.data.objects.new(s.name,me); bpy.context.scene.collection.objects.link(o); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set_from_vertices(s.n.tolist()); print('  mesh',len(s.v),'verts',len(s.f),'tris',{k:int(sum(len(p['f']) for p in s.parts if p['id']==i)) for i,k in enumerate(s.pn)},flush=True)
    def unwrap(s,angle=66,margin=.0016):
        o=s.o; me=o.data; me.uv_layers.new(name='UVMap'); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(angle),island_margin=0,area_weight=0,correct_aspect=False,scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
        uv=np.empty(len(me.loops)*2,F); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2); k=np.array([s.dens[n] for n in s.pn])[s.id[s.f[:,0]]]; uv*=k[:,None,None]; me.uv_layers[0].data.foreach_set('uv',uv.ravel()); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.pack_islands(rotate=True,scale=True,margin_method='FRACTION',margin=margin); bpy.ops.object.mode_set(mode='OBJECT'); me.uv_layers[0].data.foreach_get('uv',(u:=np.empty(len(me.loops)*2,F))); s.uv=u.reshape(-1,3,2)
    def raster(s,R):
        """which triangle covers each texel, and where in it"""
        uv=s.uv.astype(np.float64).copy(); uv[...,1]=1-uv[...,1]; q=uv*R-.5; fid=np.full((R,R),-1,np.int32); ba=np.zeros((R,R,2),F); a,b,c=q[:,0],q[:,1],q[:,2]; d=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1]); lo=np.maximum(np.floor(q.min(1)-.6).astype(int),0); hi=np.minimum(np.ceil(q.max(1)+.6).astype(int),R-1)
        for i in range(len(q)):
            if abs(d[i])<1e-12: continue
            x0,y0=lo[i]; x1,y1=hi[i]; X=np.arange(x0,x1+1)-a[i,0]; Y=(np.arange(y0,y1+1)-a[i,1])[:,None]; u=(X*(c[i,1]-a[i,1])-(c[i,0]-a[i,0])*Y)/d[i]; v=((b[i,0]-a[i,0])*Y-X*(b[i,1]-a[i,1]))/d[i]; m=(u>=-.0015)&(v>=-.0015)&(u+v<=1.0015)
            if m.any(): S1=fid[y0:y1+1,x0:x1+1]; S1[m]=i; ba[y0:y1+1,x0:x1+1][m]=np.stack([u[m],v[m]],-1)
        s.fid,s.ba=fid,ba; P=s.v[s.f]; e1,e2=P[:,1]-P[:,0],P[:,2]-P[:,0]; w=uv; du1,dv1=(w[:,1]-w[:,0]).T; du2,dv2=(w[:,2]-w[:,0]).T; D=du1*dv2-du2*dv1; D=np.where(np.abs(D)<1e-14,1e-14,D); s.Tu=np.linalg.norm((e1*dv2[:,None]-e2*dv1[:,None])/D[:,None],axis=1); s.Tv=np.linalg.norm((e2*du1[:,None]-e1*du2[:,None])/D[:,None],axis=1)
    def texels(s):
        m=s.fid>=0; f=s.f[s.fid[m]]; b=s.ba[m]; w=np.stack([1-b[:,0]-b[:,1],b[:,0],b[:,1]],1).astype(F)
        class T: pass
        t=T(); g=lambda a:np.einsum('ij,ijk->ik',w,a[f].astype(F)); t.p=g(s.v); t.n=unit(g(s.n)).astype(F); q=g(s.st); t.s,t.t=q[:,0],q[:,1]; t.id=s.id[f[:,0]]; t.x,t.y,t.z=t.p.T; t.is_=lambda n:t.id==s.pid(n); t.m=m; return t
    def finish(s,paint,size=2048,look=None,angle=66,ao=.5,bump=1.,q=(86,88,84)):
        s.mesh(); s.unwrap(angle); s.raster(size); T=s.texels(); m=T.m; print('  texels',round(m.mean(),3),'mm per texel',round(float(np.median(s.Tu[s.fid[m]]))/size*1000,2),round(time.time()-s.t0,1),'s',flush=True)
        r=paint(T); alb,h,ro=r[0],np.asarray(r[1],F),r[2]; em=r[3] if len(r)>3 and r[3] is not None else 0*h; tr=r[4] if len(r)>4 and r[4] is not None else 0*h; R=size
        def img(a,k=1): o=np.zeros((R,R,k),F) if k>1 else np.zeros((R,R),F); o[m]=a; return o
        near=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True); fill=lambda I:I[near[0],near[1]]
        H=fill(img(h*bump)); fd=fill(s.fid); gx=(np.roll(H,-1,1)-np.roll(H,1,1))*.5*R; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*.5*R
        # at the edge of an island look only inwards
        L,Rr,U,D=[np.roll(m,k,a) for k,a in((1,1),(-1,1),(1,0),(-1,0))]; gx=np.where(m&~L,(np.roll(H,-1,1)-H)*R,np.where(m&~Rr,(H-np.roll(H,1,1))*R,gx)); gy=np.where(m&~U,(np.roll(H,-1,0)-H)*R,np.where(m&~D,(H-np.roll(H,1,0))*R,gy)); gx=np.where(m&~L&~Rr,0,gx); gy=np.where(m&~U&~D,0,gy)
        nx=-gx/np.maximum(s.Tu[fd],1e-9); ny=-gy/np.maximum(s.Tv[fd],1e-9); l=np.sqrt(nx*nx+ny*ny+1); lim=1.7; k=np.minimum(1,lim/np.maximum(np.hypot(nx,ny),1e-6)); nx,ny=nx*k,ny*k; l=np.sqrt(nx*nx+ny*ny+1); Nn=np.stack([nx/l*.5+.5,ny/l*.5+.5,fill(img(np.clip(em,0,1)))],-1); A=fill(img(np.clip(alb,0,1),3)); cv=ndi.gaussian_filter(H,3)-H; cv=np.clip(.5-cv/np.maximum(np.std(cv[m])*5,1e-9),0,1)
        O=np.stack([cv,fill(img(np.clip(ro,.03,1))),fill(img(np.clip(tr,0,1)))],-1); u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8); os.makedirs(TEX+'/lo',exist_ok=True)
        for k,I,ql in(('a',A,q[0]),('n',Nn,q[1]),('m',O,q[2])): im=Image.fromarray(u8(I)); im.save(f'{TEX}/b_{s.name}_{k}.webp',quality=ql,method=4); im.resize((R//2,R//2),Image.LANCZOS).save(f'{TEX}/lo/b_{s.name}_{k}.webp',quality=ql-4,method=4)
        s.A,s.N=A,Nn; print('  painted',round(time.time()-s.t0,1),'s',{k:round(os.path.getsize(f'{TEX}/b_{s.name}_{k}.webp')/1e3) for k in 'anm'},'kB',flush=True); s.rig(ao)
    def rig(s,ao):
        o=s.o; me=o.data; mt=bpy.data.materials.new('SKIN_'+s.name); mt.use_nodes=True; me.materials.append(mt)
        kit._ORI[0]=True
        try: ao and kit.bake_ao([o],20,ao)
        except Exception as e: print('ao failed',e)
        ca=me.color_attributes.get('Col') or me.color_attributes.new('Col','BYTE_COLOR','CORNER'); c=np.ones(len(me.loops)*4,F); ca.data.foreach_get('color',c); c=c.reshape(-1,4); li=s.f.ravel(); av=np.zeros(len(s.v)); cn=np.zeros(len(s.v)); np.add.at(av,li,c[:,0]); np.add.at(cn,li,1); av/=np.maximum(cn,1)
        # hairs and stamens: a ray that starts on something this thin starts inside it
        E=np.concatenate([s.f[:,[0,1]],s.f[:,[1,2]],s.f[:,[2,0]]]); dgr=np.maximum(np.bincount(E.ravel(),minlength=len(av)),1) # twenty rays are not many: neighbours are asked too
        for _ in range(3): nb=np.bincount(E[:,0],av[E[:,1]],len(av))+np.bincount(E[:,1],av[E[:,0]],len(av)); av=.4*av+.6*nb/dgr
        dg=float(np.linalg.norm(s.v.max(0)-s.v.min(0))); fl=.66*np.clip((.0085*dg-s.rad)/(.005*dg),0,1); av=np.maximum(fl+(1-fl)*av,.05); c[:,0]=av[li]; c[:,1]=np.clip(s.st[li,0],0,1); c[:,2]=np.clip(s.st[li,1],0,1); c[:,3]=1; ca.data.foreach_set('color',c.astype(F).ravel()); me.color_attributes.active_color=ca
        ar=bpy.data.armatures.new('RIG'); ao_=bpy.data.objects.new('RIG',ar); bpy.context.scene.collection.objects.link(ao_); bpy.context.view_layer.objects.active=ao_; bpy.ops.object.select_all(action='DESELECT'); ao_.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
        for n,a,b,p in s.bones: e=ar.edit_bones.new(n); e.head=a; e.tail=b; e.roll=0; e.parent=ar.edit_bones[p] if p else None
        bpy.ops.object.mode_set(mode='OBJECT')
        for i,(n,*_) in enumerate(s.bones):
            g=o.vertex_groups.new(name=n); w=np.round(s.W[:,i],3); 
            for x in np.unique(w[w>0]): g.add(np.nonzero(w==x)[0].tolist(),float(x),'REPLACE')
        o.parent=ao_; md=o.modifiers.new('a','ARMATURE'); md.object=ao_
    def export(s):
        kit._ORI[0]=True
        for m in bpy.data.materials: m.use_nodes=False
        os.makedirs(kit.MOD,exist_ok=True); p=f'{kit.MOD}/b_{s.name}.glb'; bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',export_yup=True,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_normals=True,export_skins=True,export_influence_nb=4,export_def_bones=False,export_extras=True); print('EXPORT',s.name,round(os.path.getsize(p)/1e6,2),'MB',len(s.f),'tris',len(s.bones),'bones',round(time.time()-s.t0,1),'s',flush=True)
    def look(s,shots,res=(700,440),samples=20,sky=(.05,.16,.22),sky_e=1.2,sun=(-.3,.5,.9),sun_e=5.,name='bz'):
        """pictures with the painted skin; shots: (camera, target, lens)"""
        mt=s.o.data.materials[0]; nt=mt.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); L=nt.links; T={}
        for k in 'anm': t=T[k]=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{TEX}/b_{s.name}_{k}.webp'); t.image.colorspace_settings.name='sRGB' if k=='a' else 'Non-Color'
        L.new(T['a'].outputs[0],b.inputs['Base Color']); q=nt.nodes.new('ShaderNodeSeparateColor'); L.new(T['m'].outputs[0],q.inputs[0]); L.new(q.outputs[1],b.inputs['Roughness']); e=nt.nodes.new('ShaderNodeSeparateColor'); L.new(T['n'].outputs[0],e.inputs[0]); L.new(T['a'].outputs[0],b.inputs['Emission Color']); m=nt.nodes.new('ShaderNodeMath'); m.operation='MULTIPLY'; m.inputs[1].default_value=6; L.new(e.outputs[2],m.inputs[0]); L.new(m.outputs[0],b.inputs['Emission Strength'])
        cb=nt.nodes.new('ShaderNodeCombineColor'); iv=nt.nodes.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L.new(e.outputs[1],iv.inputs[1]); L.new(e.outputs[0],cb.inputs[0]); L.new(iv.outputs[0],cb.inputs[1]); cb.inputs[2].default_value=1; nm=nt.nodes.new('ShaderNodeNormalMap'); L.new(cb.outputs[0],nm.inputs['Color']); L.new(nm.outputs[0],b.inputs['Normal'])
        out=[]
        for i,(c,t,l) in enumerate(shots): p=f'{S}{name}_{s.name}{i}.jpg'; kit.render(p,c,t,l,res,samples,sun,sun_e,sky,sky_e); out.append(p)
        I=[Image.open(p) for p in out]; k=2 if len(I)>1 else 1; W=Image.new('RGB',(res[0]*k,res[1]*(-(-len(I)//k)))); [W.paste(m,((i%k)*res[0],(i//k)*res[1])) for i,m in enumerate(I)]; W.save(S+f'beast_{s.name}.jpg',quality=90)
def run(b,paint,shots,**k):
    """NAME.py look : pictures only. NAME.py : pictures and export"""
    lk=k.pop('light',{}); quick='look' in sys.argv
    if quick: k['size']=k.get('size',2048)//2
    b.finish(paint,**k)
    if 'nolook' not in sys.argv: b.look(shots,**lk)
    if 'look' not in sys.argv: b.export()
def flipper(b,part,root,span,back,L,chord,th,name,rows=22,cols=16,sweep=.35,curl=0.,lead=.32,notch=0.,nb=3,parent=None,dens=1.,scal=0):
    """a paddle: root point, direction outwards, direction of the trailing edge, length, chord(v), thickness at the root. Rays fan out in the texture (s across, t along)"""
    R,O,B=[np.array(a,float) for a in(root,span,back)]; O=unit(O); B=unit(B-O*O.dot(B)); N=np.cross(O,B); v=np.linspace(0,1,rows)[:,None]; u=np.linspace(0,1,cols)[None]; c=np.vectorize(chord)(v); tr=1+(scal and .05*np.sin(u*0+v*scal*2*pi)*(u>.99)); d=sweep*L*v**1.8; P=R+O*(L*v)[...,None]+B*(d+c*(u*tr-lead))[...,None]+N*(curl*L*v*v+.10*c*np.sin(u*pi)*.35)[...,None]
    t=th*(1-.86*v**.8)*(np.sin(np.clip(u,0,1)**.62*pi)**.7*.95+.05)*np.ones_like(u); C=[R+O*L*k/nb+B*(sweep*L*(k/nb)**1.8+(.2-lead)*0)+N*curl*L*(k/nb)**2 for k in range(nb+1)]; b.chain(name,C,parent); s,q=np.broadcast_arrays(u,v); b.sheet(part,P,t,b.along(name),dens,np.stack([s,q],-1)); return P
def mouth(f,hy,hz,ang,zm,hx=None,wall=.055,deep=.07,k=.05,tongue=None,fr=99.):
    """opens a closed head: the part ahead of the hinge splits along the line zm(y); the lower half swings down by ang. Returns f and the turning function for lower teeth"""
    c,s=math.cos(ang),math.sin(ang); back=lambda y,z:(hy+(y-hy)*c-(z-hz)*s,hz+(y-hy)*s+(z-hz)*c)
    def g(x,y,z):
        d=f(x,y,z); m=zm(y); up=np.maximum(d,np.minimum(m-z,y-hy)); up=smax(up,-smax(smax(d+wall,z-(m+deep),.03),np.maximum(hy+.02-y,y-fr),.03),.02); y2,z2=back(y,z); d2=f(x,y2,z2); m2=zm(y2); lo=np.maximum(np.maximum(d2,z2-m2),hy-.35-y2); lo=smax(lo,-smax(smax(d2+wall,m2-deep-z2,.03),np.maximum(hy+.02-y2,y2-fr),.03),.02)
        if tongue: lo=np.minimum(lo,tongue(x,y2,z2))
        return smin(up,lo,k*np.clip(1-(y-hy)/.25,.02,1))
    def low(p): p=np.asarray(p,float); y,z=p[...,1]-hy,p[...,2]-hz; return np.stack([p[...,0],hy+y*c+z*s,hz-y*s+z*c],-1)
    def jaw(v): a=np.arctan2(v[:,2]-hz,np.maximum(v[:,1]-hy,-.0)+1e-6); r=np.hypot(v[:,1]-hy,v[:,2]-hz); return ss(-ang*.5+.06,-ang*.5-.06,a)*ss(.0,.20,v[:,1]-hy)
    return g,low,jaw
