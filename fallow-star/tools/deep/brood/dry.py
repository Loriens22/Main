"""What animals wear where there is no water: fur, feathers, wings with dust on them. Used by the body plans of the House."""
from kin import *
from mathutils.bvhtree import BVHTree
class Dry(Brood):
    """a plan whose furs carry the way along each hair where others carry their shade"""
    def fur(s,part,of,n,L,r,lay=(0,-1,-.35),stand=.35,wild=.35,curl=.25,seed=1,where=None,w='same',st='same',only=None,seg=2,sag=.0,clump=0.):
        """n hairs on the skin `of` (a part already there, index or name): L length (number or f(points)), r half width, lay the way it is combed, stand how far it stands off"""
        P=[p for i,p in enumerate(s.parts) if (i in of if isinstance(of,(list,tuple)) else i==of if isinstance(of,int) else s.pn[p['id']]==of)]
        rg=np.random.default_rng(seed)
        for p in P:
            v,f,nn,sv=p['v'],p['f'],p['n'],p['st']; a=v[f]; ar=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1); c=a.mean(1); 
            if where is not None: ar=ar*np.clip(where(c),0,1)
            m=rg.choice(len(f),n,p=ar/ar.sum()); u=rg.random((n,2)); u=np.where(u.sum(1,keepdims=True)>1,1-u,u); b=np.stack([1-u.sum(1),u[:,0],u[:,1]],1); g=lambda q:np.einsum('ij,ijk->ik',b,q[f[m]]); X=g(v); N=unit(g(nn)); S=g(sv)
            D=np.broadcast_to(np.array(lay(X) if callable(lay) else lay,float),X.shape); D=D-N*(D*N).sum(1,keepdims=True); D=unit(D+1e-6); 
            if clump: # tufts lean together
                k=rg.choice(n,max(3,n//14)); q=X[k]; i=np.argmin(((X[:,None]-q[None])**2).sum(2),1); D=unit(D+(q[i]-X)*clump/np.maximum(np.linalg.norm(q[i]-X,axis=1,keepdims=True),1e-6)*.6)
            D=unit(D*(1-stand)+N*stand+rg.normal(0,wild*.35,X.shape)); l=(L(X) if callable(L) else np.full(n,float(L)))*(.62+.6*rg.random(n)); W=unit(np.cross(D,N)); R=r*(.75+.5*rg.random(n)); rows=[]; T=np.linspace(0,1,seg+1); 
            for t in T[:-1]: q=X-N*r*.6+D*(l*t)[:,None]+N*(l*curl*(t-t*t)*1.2)[:,None]+A(0,0,-1)*(l*sag*t*t)[:,None]; h=(R*(1-t)**.6)[:,None]; rows+= [q+W*h,q-W*h,q+N*h*.7]
            tip=X+D*l[:,None]+A(0,0,-1)*(l*sag)[:,None]; V_=np.concatenate([np.stack(rows,1),tip[:,None]],1); k=V_.shape[1]; F_=[]
            for j in range(seg-1):
                for e in range(3): a0,a1=j*3+e,j*3+(e+1)%3; F_+=[(a0,a1,a1+3),(a0,a1+3,a0+3)]
            for e in range(3): F_.append(((seg-1)*3+e,(seg-1)*3+(e+1)%3,k-1))
            F_=np.array(F_); V2=V_.reshape(-1,3); F2=(F_[None]+np.arange(n)[:,None,None]*k).reshape(-1,3); al=np.concatenate([np.repeat(T[:-1],3),[1.]]); wt=p['w'] if isinstance(w,str) and w=='same' else w
            if callable(wt): # the hair goes with the skin at its root
                wr={kk:np.repeat(np.broadcast_to(a_,(n,)),k) for kk,a_ in wt(X).items()}; wt=wr
            sk=np.repeat(S,k,axis=0); q=s.add(part,V2,F2,None,sk,wt,.22,base=None); q['al']=np.tile(al,n); q['per']=k; q['root']=X; q['on']=(s.pn[p['id']],); q['b']=np.repeat(X,k,axis=0) if s.at is None else q['b']
    def feather(s,part,a,b,wd,w=None,th=.004,bend=.0,n=9,m=5,curve=(0,0,0),up=(0,0,1),dens=.5,tipw=.55,rows=None):
        """one feather from a to b"""
        a,b=A(*a),A(*b); d=b-a; t=np.linspace(0,1,n); u=np.linspace(-1,1,m); x=unit(np.cross(d,A(*up))); z=unit(np.cross(x,d)); Wd=wd*np.minimum(1,(t+.03)*6)**.6*np.where(t>tipw,np.sqrt(np.maximum(.02,1-((t-tipw)/(1-tipw))**2.2)),1); P=a+d*t[:,None,None]+x*(u[None,:,None]*Wd[:,None,None])*1.+z*((-(u**2)*wd*.22+bend*np.linalg.norm(d)*0)[None,:,None])+z*(bend*np.linalg.norm(d)*(t*t))[:,None,None]+A(*curve)*(t*t)[:,None,None]; P=np.asarray(P,float); keep=s.at; p=s.sheet(part,P,th,w,dens,np.stack(np.broadcast_arrays(t[:,None],(u*.5+.5)[None]),-1)); return p
    def mirror(s,frm=0):
        n=len(s.parts); super().mirror(frm)
        for q in s.parts[n:]:
            if 'root' in q: q['root']=q['root']*[-1,1,1]
    def unwrap(s,angle=66,margin=.0022):
        """hair takes no room on the sheet: each one looks up the spot of skin it grows from"""
        off=0; s.als=[]; s.furf=np.zeros(len(s.f),bool); rng=[]; fo=0
        for p in s.parts:
            if 'al' in p: s.als.append((off,off+len(p['v']),p['al'])); s.furf[fo:fo+len(p['f'])]=True; rng.append((p,off,fo))
            off+=len(p['v']); fo+=len(p['f'])
        me=s.o.data; h=s.furf
        if h.any(): vh=np.zeros(len(s.v),bool); vh[s.f[h].ravel()]=True; me.polygons.foreach_set('hide',h); me.vertices.foreach_set('hide',vh); ed=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',ed); me.edges.foreach_set('hide',vh[ed.reshape(-1,2)].any(1)); me.update()
        super().unwrap(angle,margin)
        if not h.any(): return
        me=s.o.data; me.polygons.foreach_set('hide',np.zeros(len(h),bool)); me.vertices.foreach_set('hide',np.zeros(len(s.v),bool)); me.edges.foreach_set('hide',np.zeros(len(me.edges),bool)); trees={}
        for p,o,f0 in rng:
            on=p['on']
            if on not in trees: fi=np.nonzero(np.isin(s.id[s.f[:,0]],[s.pn.index(q) for q in on]))[0]; vv,ix=np.unique(s.f[fi],return_inverse=True); trees[on]=(fi,BVHTree.FromPolygons(s.v[vv].tolist(),ix.reshape(-1,3).tolist()))
            fi,T=trees[on]; k=p['per']; n=len(p['v'])//k; X=p['root']; uv=np.zeros((n,2))
            for i in range(n):
                loc,_,j,_=T.find_nearest(X[i]); a,b,c=s.v[s.f[fi[j]]]; q=A(*loc); e0,e1,e2=b-a,c-a,q-a; d00,d01,d11,d20,d21=e0@e0,e0@e1,e1@e1,e2@e0,e2@e1; dn=max(d00*d11-d01*d01,1e-20); v=(d11*d20-d01*d21)/dn; w=(d00*d21-d01*d20)/dn; v,w=np.clip([v,w],0,1); u=s.uv[fi[j]]; uv[i]=u[0]*(1-v-w)+u[1]*v+u[2]*w
            m=len(p['f']); s.uv[f0:f0+m]=np.repeat(uv,m//n,axis=0)[:,None,:]
        me.uv_layers[0].data.foreach_set('uv',s.uv.astype(F).ravel()); me.update()
def skst(y1,y0,zm=0.):
    """along the body from the nose, and up round it"""
    return lambda v:np.stack([np.clip((y1-v[...,1])/(y1-y0),0,1),np.arctan2(v[...,2]-zm,np.abs(v[...,0]))/pi+.5],-1).reshape(-1,2)
def half(b,part,ys,W,H,z0,a0,a1,th,w,st,n=17,skew=0.,bulge=None,dens=1.):
    """half a vault over the back, right side: rows along ys, from the middle (a0) down to the edge (a1), angles from the vertical"""
    P=[]
    for i,y in enumerate(ys):
        t=i/(len(ys)-1); row=[]
        for a in np.linspace(a0,a1,n): q=1+(bulge(t,(a-a0)/(a1-a0)) if bulge else 0); row.append((max(0,math.sin(a))**.9*W(t)*q*(1 if a>0 else -1),y-skew*(a-a0)**2,z0+math.cos(a)*H(t)*q))
        P.append(row)
    P=np.array(P); p=b.sheet(part,P,th,w,dens,st(P)); own(b,len(b.parts)-1); return P
def legs3(b,rows,part='leg@a:shell',par='root',**k):
    for i,(p,a,L,r,prof) in enumerate(rows):
        d=A(math.cos(a),math.sin(a),0); p=A(*p); limb(b,part,f'leg_{i}_R',[p+d*L*x+A(0,0,z) for x,z in prof],r,par,'leg',seed=i,**k)
def quad(b,legs,part='leg@a',cls='skin',paw=True,k=11):
    """legs: name -> joints and radii, all on the right side"""
    for n,(P,R,par) in legs.items(): limb(b,f'{part}:{cls}',n,P,R,par,'leg',k=k)
