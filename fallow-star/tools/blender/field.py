"""Bodies that flow into each other: a shape is a distance field f(x,y,z) (inside < 0), meshed, pulled onto the true surface, thinned and shaded from the field itself.
Openings and colour borders are cut along the zero line of a second field, so their edges are clean whatever the size of the triangles."""
from kit import *
import numpy as np
from skimage import measure
L2=lambda *a:np.sqrt(sum(q*q for q in a))
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def rbox(x,y,z,hx,hy,hz,r): qx,qy,qz=np.abs(x)-hx+r,np.abs(y)-hy+r,np.abs(z)-hz+r; return L2(np.maximum(qx,0),np.maximum(qy,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,np.maximum(qy,qz)),0)-r
def rrect2(a,b,ha,hb,r): qa,qb=np.abs(a)-ha+r,np.abs(b)-hb+r; return L2(np.maximum(qa,0),np.maximum(qb,0))+np.minimum(np.maximum(qa,qb),0)-r
def cone(x,y,z,a,b,ra,rb):
    """round cone between two points"""
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.sqrt(d@d); u=d/L; px,py,pz=x-a[0],y-a[1],z-a[2]; t=px*u[0]+py*u[1]+pz*u[2]; r=np.sqrt(np.maximum(px*px+py*py+pz*pz-t*t,0)); k=np.clip(t/L,0,1); q=np.maximum(np.maximum(-t,t-L),0); s=r-(ra+(rb-ra)*k); return np.where(q>0,np.sqrt(np.maximum(s,0)**2+q*q)+np.minimum(s,0),np.maximum(s,np.maximum(-t,t-L)))
def grad(f,P,e=2e-3):
    G=np.empty_like(P)
    for i in range(3): d=np.zeros(3); d[i]=e; A,B=P+d,P-d; G[:,i]=f(A[:,0],A[:,1],A[:,2])-f(B[:,0],B[:,1],B[:,2])
    return G/(2*e)
def onto(f,P,n=6):
    P=P.copy()
    for _ in range(n): g=grad(f,P); d=f(P[:,0],P[:,1],P[:,2]); P-=g*(np.clip(d,-.05,.05)/np.maximum((g*g).sum(1),.05))[:,None]
    return P
def unit(N): return N/np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]
def mesh(f,lo,hi,step,thin=0.,sharp=None):
    """thin: share of the triangles kept"""
    lo,hi=np.array(lo,float),np.array(hi,float); n=np.ceil((hi-lo)/step).astype(int)+1; ax=[lo[i]+step*np.arange(n[i]) for i in range(3)]; X,Y,Z=np.meshgrid(*ax,indexing='ij'); D=f(X,Y,Z).astype(np.float32)
    Vv,F,_,_=measure.marching_cubes(D,0.,spacing=(step,)*3); Vv=onto(f,Vv+lo); F=F[:,::-1] # outward
    if thin:
        me=bpy.data.meshes.new('t'); me.from_pydata(Vv.tolist(),[],F.tolist()); o=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=thin; dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg).to_mesh(); e.calc_loop_triangles(); k=len(e.vertices); a=np.empty(k*3); e.vertices.foreach_get('co',a); t=np.empty(len(e.loop_triangles)*3,np.int32); e.loop_triangles.foreach_get('vertices',t); Vv=onto(f,a.reshape(-1,3)); F=t.reshape(-1,3); bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    c=Vv[F]; nn=np.cross(c[:,1]-c[:,0],c[:,2]-c[:,0]); g=grad(f,c.mean(1)); w=(nn*g).sum(1)<0; F[w]=F[w][:,::-1]; ok=np.linalg.norm(nn,axis=1)>1e-10; return Vv,F[ok]
def cut(Vv,F,g,keep=1):
    """keeps the part where g*keep > 0; returns also the other part"""
    d=g(Vv[:,0],Vv[:,1],Vv[:,2])*keep; d=np.where(np.abs(d)<1e-6,1e-6,d); P=list(map(tuple,Vv)); E={}; A,B=[],[]
    def mid(i,j):
        k=(min(i,j),max(i,j))
        if k not in E:
            lo,hi=(i,j) if d[i]>0 else (j,i); a,b=Vv[lo].copy(),Vv[hi].copy()
            for _ in range(10):
                m=(a+b)/2
                if g(*[np.array([q]) for q in m])[0]*keep>0: a=m
                else: b=m
            E[k]=len(P); P.append(tuple((a+b)/2))
        return E[k]
    for t in F:
        s=d[t]>0; n=int(s.sum())
        if n==3: A.append(tuple(t)); continue
        if n==0: B.append(tuple(t)); continue
        i=int(np.argmax(s)) if n==1 else int(np.argmin(s)); a,b,c=t[i],t[(i+1)%3],t[(i+2)%3]; p,q=mid(a,b),mid(a,c); one,two=[(a,p,q)],[(p,b,c),(p,c,q)]
        (A if n==1 else B).extend(one); (B if n==1 else A).extend(two)
    P=np.array(P); return P,np.array(A,int).reshape(-1,3),np.array(B,int).reshape(-1,3)
def compact(P,F): u,i=np.unique(F.ravel(),return_inverse=True); return P[u],i.reshape(-1,3)
def edge(P,F):
    """border loops of a cut mesh, each a list of points in order"""
    from collections import defaultdict
    c=defaultdict(int)
    for a,b,d in F:
        for i,j in((a,b),(b,d),(d,a)): c[(i,j)]+=1
    nx={i:j for (i,j) in c if (j,i) not in c}; L=[]
    while nx:
        s=next(iter(nx)); q=[s]; k=nx.pop(s)
        while k!=s and k in nx: q.append(k); k=nx.pop(k)
        L.append([V(P[i]) for i in q])
    return L
def lay(name,parts,f,parent=None,origin=(0,0,0),flat=()):
    """object out of [(P,F,material)...] with normals from the field f and box mapping. name may be a list to put more into"""
    me=bpy.data.meshes.new(name); VV,FF,MM,NN,UU=[],[],[],[],[]; k=0; mats=[]
    for it in parts:
        P,F,m=it[:3]; h=it[3] if len(it)>3 else f; s=it[4] if len(it)>4 else 1; P,F=compact(P,F); N=unit(grad(h,P))*s; F=F if s>0 else F[:,::-1]
        if m not in mats: mats.append(m)
        t=TILE.get(m.split('#')[0],1.); c=P[F]; fn=np.abs(np.cross(c[:,1]-c[:,0],c[:,2]-c[:,0])); a=fn.argmax(1); U=np.empty((len(F),3,2)); 
        for ax,(i,j) in enumerate(((1,2),(0,2),(0,1))): w=a==ax; U[w,:,0]=c[w][:,:,i]/t; U[w,:,1]=c[w][:,:,j]/t
        VV.append(P-np.array(origin)); FF.append(F+k); MM+= [mats.index(m)]*len(F); NN.append(N); UU.append(U); k+=len(P)
    P,F,N,U=np.vstack(VV),np.vstack(FF),np.vstack(NN),np.vstack(UU); me.from_pydata(P.tolist(),[],F.tolist()); me.polygons.foreach_set('material_index',MM); me.polygons.foreach_set('use_smooth',[True]*len(F)); [me.materials.append(mat(m)) for m in mats]
    uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',U.reshape(-1).astype(np.float32)); me.normals_split_custom_set_from_vertices(N.tolist()); me.update(); o=bpy.data.objects.new(name,me); o.location=origin; o['field']=1; bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
def sticker(f,P0,ux,uy,off=0.):
    """(s,t,h) -> a point of the surface near P0, with s along ux and t along uy; for plates, lines and letters on a flowing body"""
    P0,ux,uy=np.array(P0,float),np.array(ux,float),np.array(uy,float); ux/=np.linalg.norm(ux); uy/=np.linalg.norm(uy); n=np.cross(ux,uy)
    def S(s,t,h):
        a=P0+ux*s+uy*t; lo,hi=.6,-.6 # come down along the plate's own normal
        q=np.linspace(.6,-.6,49); v=f(*(a[i]+n[i]*q for i in range(3))); w=np.where(v<=0)[0]
        if len(w) and w[0]>0:
            lo,hi=q[w[0]-1],q[w[0]]
            for _ in range(16):
                m=(lo+hi)/2
                if f(*(np.array([a[i]+n[i]*m]) for i in range(3)))[0]>0: lo=m
                else: hi=m
        else: lo=hi=0.
        p=(a+n*(lo+hi)/2)[None]; g=unit(grad(f,p))[0]; return tuple(p[0]+g*(h+off))
    return S
