import numpy as np, os
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from PIL import Image
OUT=os.path.join(os.path.dirname(__file__),'../../public/tex')
def rng(s): return np.random.default_rng(s)
def noise(n,beta=2.0,seed=0,lo=1,hi=None,ax=1.0,ay=1.0):
    """tileable spectral noise 0..1 ; ax/ay stretch (bigger = smoother along that axis)"""
    r=rng(seed); f=np.fft.fft2(r.standard_normal((n,n)))
    ky=np.fft.fftfreq(n)[:,None]*n*ay; kx=np.fft.fftfreq(n)[None,:]*n*ax
    k=np.sqrt(kx*kx+ky*ky); k[0,0]=1e9
    a=k**(-beta/2*1.0); a[k<lo]=0
    if hi: a*=np.exp(-(k/hi)**2)
    h=np.real(np.fft.ifft2(f*a)); h-=h.mean(); h/=h.std()+1e-9
    return np.clip(h*0.18+0.5,0,1)
def worley(n,count,seed,k=2,ax=1.0,ay=1.0):
    r=rng(seed); p=r.random((count,2)); P=np.concatenate([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)])
    ids=np.tile(np.arange(count),9); s=np.array([ax,ay]); t=cKDTree(P*s)
    y,x=np.mgrid[0:n,0:n]; q=np.stack([(x+.5)/n,(y+.5)/n],-1).reshape(-1,2)*s
    d,i=t.query(q,k=list(range(1,k+1)),workers=1); return [d[:,j].reshape(n,n)*np.sqrt(count) for j in range(k)],ids[i[:,0]].reshape(n,n)
def blur(a,s): return ndi.gaussian_filter(a,s,mode='wrap')
def ss(a,b,x):
    t=np.clip((x-a)/(b-a+1e-9),0,1); return t*t*(3-2*t)
def mix(a,b,t):
    a=np.asarray(a,float);b=np.asarray(b,float)
    if np.ndim(t)==2 and (a.ndim in(1,3) or b.ndim in(1,3)): t=t[...,None]
    return a*(1-t)+b*t
def col(h): return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
def flat(n,c): return np.ones((n,n,3))*(col(c) if isinstance(c,str) else np.array(c))
def grid(n): 
    y,x=np.mgrid[0:n,0:n]; return (x+.5)/n,(y+.5)/n
def normal(h,strength):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*strength; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*strength
    v=np.stack([-gx,gy,np.ones_like(h)],-1); v/=np.linalg.norm(v,axis=-1,keepdims=True); return v*.5+.5
def cavity(h,s=6,k=6): return np.clip(1-np.clip(blur(h,s)-h,0,1)*k,0.25,1)
def scratches(n,count,seed,width=1,lmin=.05,lmax=.3,ang=None):
    from PIL import ImageDraw
    r=rng(seed); im=Image.new('L',(n*2,n*2),0); d=ImageDraw.Draw(im)
    for _ in range(count):
        x,y=r.random(2)*n*2; a=r.random()*np.pi*2 if ang is None else ang+r.normal()*.12; l=r.uniform(lmin,lmax)*n*2
        for ox in(-2*n,0,2*n):
            for oy in(-2*n,0,2*n): d.line([x+ox,y+oy,x+ox+np.cos(a)*l,y+oy+np.sin(a)*l],fill=int(r.uniform(80,255)),width=width)
    return np.asarray(im.resize((n,n),Image.BOX),float)/255
def panels(n,seed,cuts=5,minw=.08,gap=.004,rows=None):
    """recursive panel split on a torus tile: returns edge distance (tile units), id map"""
    r=rng(seed); rects=[(0,0,1,1)]; out=[]
    def split(x,y,w,h,d):
        if d==0 or (w<minw*2 and h<minw*2): out.append((x,y,w,h)); return
        if (w>h and w>=minw*2) or h<minw*2:
            c=np.round(r.uniform(.3,.7)*w*64)/64; c=min(max(c,minw),w-minw); split(x,y,c,h,d-1); split(x+c,y,w-c,h,d-1)
        else:
            c=np.round(r.uniform(.3,.7)*h*64)/64; c=min(max(c,minw),h-minw); split(x,y,w,c,d-1); split(x,y+c,w,h-c,d-1)
    split(0,0,1,1,cuts); X,Y=grid(n); D=np.zeros((n,n)); I=np.zeros((n,n),int)
    for i,(x,y,w,h) in enumerate(out):
        a,b,c,e=[int(round(v*n)) for v in(x,x+w,y,y+h)]
        xs=X[c:e,a:b];ys=Y[c:e,a:b]
        D[c:e,a:b]=np.minimum(np.minimum(xs-x,x+w-xs),np.minimum(ys-y,y+h-ys)); I[c:e,a:b]=i
    return D,I,out
def dots(n,pts,rad):
    """distance-field dots at pts (tile units)"""
    t=cKDTree(np.concatenate([np.array(pts)+[i,j] for i in(-1,0,1) for j in(-1,0,1)])); X,Y=grid(n)
    d,_=t.query(np.stack([X,Y],-1).reshape(-1,2),distance_upper_bound=rad*3); d=np.where(np.isfinite(d),d,rad*3); return d.reshape(n,n)/rad
GROUND={'dirt','gravel','asphalt','drygrass','soil','rock','basalt','sand','regolith','ice','snow','sulfur','concrete'}
def save(name,alb,h,rough,metal=0.0,ao=None,tint=None,ns=8.0,q=86,extra_n=None):
    n=h.shape[0]; os.makedirs(OUT,exist_ok=True)
    A=np.clip(alb,0,1)
    if tint is not None:
        im=np.dstack([A,np.clip(tint,0.004,1)]); Image.fromarray((im*255+.5).astype(np.uint8),'RGBA').save(f'{OUT}/{name}_a.webp',quality=q,method=4,exact=True,alpha_quality=80)
    else: Image.fromarray((A*255+.5).astype(np.uint8)).save(f'{OUT}/{name}_a.webp',quality=q,method=4)
    N=normal(h,ns*n/1024) if extra_n is None else extra_n
    Image.fromarray((N*255+.5).astype(np.uint8)).save(f'{OUT}/{name}_n.webp',quality=88,method=4)
    if ao is None: ao=cavity(h)
    o=np.dstack([np.broadcast_to(np.clip(v,0,1),(n,n)) for v in(ao,rough,metal)])
    Image.fromarray((o*255+.5).astype(np.uint8)).save(f'{OUT}/{name}_o.webp',quality=84,method=4)
    if name in GROUND:
        hh=np.clip((h-np.percentile(h,1))/(np.percentile(h,99)-np.percentile(h,1)+1e-6),0,1); u=lambda x:(np.clip(x,0,1)*255+.5).astype(np.uint8); g3=lambda x:np.repeat(np.broadcast_to(x,(n,n))[...,None],3,-1)
        Image.fromarray(np.hstack([u(A),u(g3(hh))])).save(f'{OUT}/g_{name}_a.webp',quality=86,method=4); Image.fromarray(np.hstack([u(np.dstack([N[...,0],N[...,1],np.broadcast_to(rough,(n,n))])),u(g3(ao))])).save(f'{OUT}/g_{name}_p.webp',quality=86,method=4)
    return name
