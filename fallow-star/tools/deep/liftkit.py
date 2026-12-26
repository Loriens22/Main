"""Shapes and skins for the animals of Lyravia. The pictures show them built of boxes; here the same proportions are grown: soft-edged blocks of flesh, plates and pelt that keep the outline readable from far away."""
from limbs import *
def rb(x,y,z,c,h,r):
    """block with round edges: centre, half sizes, radius"""
    q=[np.abs(a-b)-(e-r) for a,b,e in zip((x,y,z),c,h)]; m=np.maximum; return np.sqrt(m(q[0],0)**2+m(q[1],0)**2+m(q[2],0)**2)+np.minimum(m(m(q[0],q[1]),q[2]),0)-r
def rbt(x,y,z,c,h,r,ry=0.,rx=0.,rz=0.):
    """the same, turned about its centre: rx nods, ry leans to the side, rz turns"""
    x,y,z=x-c[0],y-c[1],z-c[2]
    if rz: a,b=math.cos(rz),math.sin(rz); x,y=x*a+y*b,-x*b+y*a
    if rx: a,b=math.cos(rx),math.sin(rx); y,z=y*a+z*b,-y*b+z*a
    if ry: a,b=math.cos(ry),math.sin(ry); x,z=x*a-z*b,x*b+z*a
    return rb(x,y,z,(0,0,0),h,r)
def edgeness(P,c,h):
    """0 in the middle of a face of a block, 1 on its edges"""
    q=np.abs((P-np.array(c,F))/np.array(h,F)); q=np.sort(q,1); return q[:,1]
def steps(P,f,seed=0,k=.5):
    """every place gets the number of the small cell it lies in: breaks a border into scales"""
    d1,d2,i=cell(P,f,seed,k); return d1,d2,i
def scales(P,f,seed=0,jit=.7,sharp=.10):
    d1,d2,i=cell(P,f,seed,jit); g=ss(0,sharp*3,d2-d1); return g,i
def blend(v,a,b,axis=2): return ss(a,b,v[:,axis])
def tuft(b,part,P,N,D,L,w,k=3,bend=.35,weight=None,dens=.35,rg=None,rows=5,curl=0.):
    """hair or grass laid on a skin: flat tapering blades. P roots, N normals, D lie direction, L length, w width; all blades become one part"""
    n=len(P); rg=rg or np.random.default_rng(1); t=np.linspace(0,1,rows); D=unit(D-N*np.einsum('ij,ij->i',D,N)[:,None]); S=np.cross(N,D); L=np.broadcast_to(L,(n,)); w=np.broadcast_to(w,(n,)); V=[]; NN=[]; ST=[]
    for i,q in enumerate(t):
        h=N*(L*q*(1-bend*q)*(1-q*bend*.8))[:,None]+D*(L*(bend*q**1.5+.10*q))[:,None]; tw=curl*q; s=S*math.cos(tw)+N*math.sin(tw); ww=w*(1-q**2.2)*.5+.0002; c=P+h
        for sg in(-1,1): V.append(c+s*(ww*sg)[:,None]); NN.append(unit(N*.75+D*(.5*q)+s*sg*.35)); ST.append(np.stack([np.full(n,q),rg.uniform(0,1,n) if False else np.full(n,.5+.5*sg*.0)],1))
    V=np.stack(V,1); NN=np.stack(NN,1); r2=rg.uniform(0,1,n); ST=np.stack([np.stack([np.full(n,t[i//2]),r2],1) for i in range(2*rows)],1); q=[]
    for i in range(rows-1): a=2*i; q+= [[a,a+1,a+3],[a,a+3,a+2]]
    q=np.array(q); f=(np.arange(n)[:,None,None]*2*rows+q[None]).reshape(-1,3); v=V.reshape(-1,3); nn=NN.reshape(-1,3); fl=np.einsum('ij,ij->i',np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),nn[f].mean(1))<0; f[fl]=f[fl][:,::-1]; k=len(v); return b.add(part,v,f,nn,ST.reshape(-1,2),weight,dens)
def onskin(p,n,rg,ok=None):
    """n random places on a part that is already there: point, normal"""
    v,f=p['v'],p['f']; a=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1); c=v[f].mean(1); m=p['n'][f].mean(1)
    if ok is not None: a=a*ok(c,unit(m))
    i=rg.choice(len(f),n,p=a/a.sum()); u=rg.uniform(0,1,(n,2)); s=u.sum(1)>1; u[s]=1-u[s]; w=np.stack([1-u.sum(1),u[:,0],u[:,1]],1); return np.einsum('ij,ijk->ik',w,v[f[i]]),unit(np.einsum('ij,ijk->ik',w,p['n'][f[i]]))
def near(b,frm=0):
    """weights copied from the nearest point of an earlier part (hair moves with the skin under it)"""
    return None
def follow(b,p):
    """weights for something that sits on part p"""
    from scipy.spatial import cKDTree
    W=b.matrix(p); K=cKDTree(p['v']); nm=[x[0] for x in b.bones]
    def w(v): i=K.query(v)[1]; return {n:W[i,j] for j,n in enumerate(nm) if W[i,j].any()}
    return w
