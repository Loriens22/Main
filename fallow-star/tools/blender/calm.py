"""light maps, evened out along the real surfaces of a room (numpy and scipy only; used by kit.py while baking and by lmcalm.py afterwards)"""
import numpy as np
def edges(a,m,w=8):
    """round every island its border light runs on for a few texels, so that a seam never mixes with what lies beside it on the map"""
    from scipy import ndimage as nd
    d,i=nd.distance_transform_edt(~m,return_indices=True); return np.where((d<=w)[...,None],a[i[0],i[1]],a if a.max()>0 else 0)
def calm(a,cov,pos,nor,r=.42,rng=.42,it=2):
    """the map cuts a room into thousands of little islands, and no picture filter sees past the edge of one. This one works in the room itself: every texel takes the mean
    of what lies round it on the same surface (same plane, same facing, light not too different), so stains go and the shadow along a beam stays"""
    from scipy.spatial import cKDTree
    m=cov&(np.abs(nor).max(-1)>.05)&np.isfinite(pos).all(-1); P=pos[m].astype(np.float64); N=nor[m].astype(np.float64); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; C=np.maximum(a[m],0).astype(np.float64); eps=.0025
    c=.07; key=np.concatenate([np.floor(P/c),np.round(N*2.4)],1).astype(np.int64); key-=key.min(0); mul=np.cumprod(np.r_[1,(key.max(0)+1)[:-1]]); u,inv=np.unique(key@mul,return_inverse=True); n=np.bincount(inv).astype(float); mean=lambda v: np.stack([np.bincount(inv,v[:,i])/n for i in range(v.shape[1])],1); q=mean(P); nn=mean(N); nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9; v=mean(C); w0=np.minimum(n,12)
    T=cKDTree(np.concatenate([q,nn*1.5],1)); K=min(90,len(q))
    def go(Q,M,L0):
        out=np.empty_like(L0)
        for s in range(0,len(Q),20000):
            e=slice(s,s+20000); d,i=T.query(np.concatenate([Q[e],M[e]*1.5],1),k=K,distance_upper_bound=r*1.6,workers=-1); bad=i>=len(q); i=np.where(bad,0,i); D=q[i]-Q[e][:,None]; off=np.abs((D*M[e][:,None]).sum(-1)); l=np.log(v[i].mean(-1)+eps)-np.log(L0[e].mean(-1)+eps)[:,None]
            w=np.where(bad,0,w0[i]*np.exp(-(D*D).sum(-1)/(2*(r*.55)**2)-(off/.018)**2-(l/rng)**2/2)); W=w.sum(1)[:,None]; o=(w[...,None]*v[i]).sum(1)/np.maximum(W,1e-12); out[e]=np.where(W>1e-6,o,L0[e])
        return out
    for _ in range(it): v=go(q,nn,v)
    o=go(P,N,C); b=a.copy(); b[m]=o; b=edges(b,m); print('  calmed',len(q),'cells, mean',round(float(C.mean()),4),'->',round(float(o.mean()),4),flush=True); return np.maximum(b,0)
