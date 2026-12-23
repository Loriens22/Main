"""lmfix.py MODEL LIGHTMAP PASS[,PASS]   repairs baked light after the fact, from raw/MODEL.glb and public/lm/LIGHTMAP_PASS.webp
Strips a few texels wide are too thin for the denoiser and keep their sampling noise. Each texel's place in the room is rebuilt from the model,
then noisy texels are averaged with others on the same surface nearby. Door leaves, whose only corners sit inside the frame, take the light of the wall beside them."""
import sys,os,json,struct,time
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); mdl,lm,ps=sys.argv[1:4]; ps=ps.split(','); t0=time.time(); f=f'{R}/raw/{mdl}.glb'
b=bytearray(open(f,'rb').read()); jl=struct.unpack_from('<I',b,12)[0]; J=json.loads(bytes(b[20:20+jl])); B=20+jl+8
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def acc(i,view=False):
    a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; dt=np.dtype(CT[a['componentType']]); n=NC[a['type']]; s=v.get('byteStride') or dt.itemsize*n
    arr=np.ndarray((a['count'],n),dt,b,B+v.get('byteOffset',0)+a.get('byteOffset',0),(s,dt.itemsize))
    if view: return arr
    x=arr.astype(np.float64) if dt.kind=='f' or a.get('normalized') else arr.copy()
    return x/np.iinfo(dt).max if a.get('normalized') and dt.kind!='f' else x
def mat(n):
    if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
    M=np.eye(4); x,y,z,w=n.get('rotation',[0,0,0,1]); M[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])@np.diag(n.get('scale',[1,1,1])); M[:3,3]=n.get('translation',[0,0,0]); return M
W={}; par={c:i for i,n in enumerate(J['nodes']) for c in n.get('children',[])}
def world(i):
    if i not in W: W[i]=(world(par[i]) if i in par else np.eye(4))@mat(J['nodes'][i])
    return W[i]
def ext(i,k):
    while True:
        n=J['nodes'][i]; e=n.get('extras',{}); 
        if k in e: return e[k]
        m=J['meshes'][n['mesh']].get('extras',{}) if 'mesh' in n else {}
        if k in m: return m[k]
        if i not in par: return None
        i=par[i]
im=[np.asarray(Image.open(f'{R}/public/lm/{lm}_{p}.webp').convert('RGB')).astype(np.float32)/255 for p in ps]; S=im[0].shape[0]; im=[a*a for a in im]
pos=np.zeros((S,S,3),np.float32); nor=np.zeros((S,S,3),np.float32); cov=np.zeros((S,S),bool); inn=np.full((S,S),-1e9,np.float32); nt=0; doors=[]
for i,n in enumerate(J['nodes']):
    if 'mesh' not in n: continue
    M=world(i); N3=np.linalg.inv(M[:3,:3]).T
    for p in J['meshes'][n['mesh']]['primitives']:
        A=p['attributes']
        nm=n.get('name','')+' '+(J['nodes'][par[i]].get('name','') if i in par else '')
        if 'COLOR_0' in A and 'A_door' in nm: doors.append((p,M,N3))
        if ext(i,'lm')!=lm or 'TEXCOORD_1' not in A: continue
        P=acc(A['POSITION'])@M[:3,:3].T+M[:3,3]; Q=acc(A['NORMAL'])@N3.T; Q/=np.linalg.norm(Q,axis=1,keepdims=True)+1e-9; U=acc(A['TEXCOORD_1'])*S-.5; I=acc(p['indices']).ravel().astype(int).reshape(-1,3); nt+=len(I)
        for t in I:
            u=U[t]; lo=np.maximum(np.floor(u.min(0)-.5).astype(int),0); hi=np.minimum(np.ceil(u.max(0)+.5).astype(int),S-1)
            if (hi<lo).any(): continue
            e1=u[1]-u[0]; e2=u[2]-u[0]; d=e1[0]*e2[1]-e1[1]*e2[0]
            if abs(d)<1e-9: continue
            X,Y=np.meshgrid(np.arange(lo[0],hi[0]+1),np.arange(lo[1],hi[1]+1)); dx=X-u[0,0]; dy=Y-u[0,1]; b1=(dx*e2[1]-dy*e2[0])/d; b2=(dy*e1[0]-dx*e1[1])/d; b0=1-b1-b2
            h=np.stack([b0*abs(d)/np.hypot(*(u[2]-u[1])).clip(1e-6),b1*abs(d)/np.hypot(*e2).clip(1e-6),b2*abs(d)/np.hypot(*e1).clip(1e-6)]).min(0) # distance inside, in texels
            k=(h>-.6)&(h>inn[Y,X])
            if not k.any(): continue
            y=Y[k]; x=X[k]; bb=np.clip(np.stack([b0[k],b1[k],b2[k]],1),0,1); bb/=bb.sum(1,keepdims=True); pos[y,x]=bb@P[t]; nor[y,x]=bb@Q[t]; cov[y,x]=True; inn[y,x]=h[k]
print(mdl,lm,S,'tris',nt,'coverage',cov.mean().round(3),round(time.time()-t0,1),'s',flush=True)
thin=cov&~nd.binary_opening(cov,np.ones((9,9),bool)); ty,tx=np.nonzero(thin); cy,cx=np.nonzero(cov); PC=pos[cy,cx]; NC_=nor[cy,cx]; NC_/=np.linalg.norm(NC_,axis=1,keepdims=True)+1e-9; tr=cKDTree(PC); C=[a[cy,cx] for a in im]; out=[a.copy() for a in im]
print('thin',len(ty),flush=True)
for s in range(0,len(ty),60000):
    y=ty[s:s+60000]; x=tx[s:s+60000]; p=pos[y,x]; n=nor[y,x]; n=n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9); d,j=tr.query(p,k=72,distance_upper_bound=.55,workers=-1); ok=j<len(PC); j=np.where(ok,j,0); dv=PC[j]-p[:,None]; sim=np.einsum('ijk,ik->ij',NC_[j],n); off=np.abs(np.einsum('ijk,ik->ij',dv,n)); w=np.exp(-(np.where(ok,d,9)/.2)**2)*(sim>.9)*(off<.05)
    for o,c in zip(out,C):
        v=c[j]; l=v.mean(-1); ml=(l*w).sum(1)/(w.sum(1)+1e-9); w2=w*(l>ml[:,None]*.25)*(l<ml[:,None]*4+.02); r=(v*w2[...,None]).sum(1)/(w2.sum(1)[:,None]+1e-9); g=(w2>.02).sum(1)>=5; o[y[g],x[g]]=r[g]
# colour: lossy storage leaves tinted blocks in the dark, so the hue of the light is averaged over about a third of a metre and only its strength is kept per texel
ax=np.abs(NC_).argmax(1); key=np.floor(PC/.15).astype(np.int64); key=((key[:,0]+4096)*8192+(key[:,1]+4096))*8192+(key[:,2]+4096); key=key*6+ax*2+(NC_[np.arange(len(ax)),ax]>0); _,inv,cnt=np.unique(key,return_inverse=True,return_counts=True); vm=lambda v:np.stack([np.bincount(inv,v[:,q])/cnt for q in range(v.shape[1])],1)
VP=vm(PC.astype(np.float64)); VN=vm(NC_.astype(np.float64)); VC=[vm(o[cy,cx].astype(np.float64)) for o in out]; vt=cKDTree(VP)
for s in range(0,len(cy),150000):
    y=cy[s:s+150000]; x=cx[s:s+150000]; d,j=vt.query(PC[s:s+150000],k=20,distance_upper_bound=.7,workers=-1); ok=j<len(VP); j=np.where(ok,j,0); w=np.exp(-(np.where(ok,d,9)/.32)**2)*(np.einsum('ijk,ik->ij',VN[j],NC_[s:s+150000])>.7)
    for o,v in zip(out,VC): c=(v[j]*w[...,None]).sum(1); Y=c@[.3,.6,.1]; g=Y>1e-7; o[y[g],x[g]]=(o[y[g],x[g]]@np.float32([.3,.6,.1]))[:,None]*(c[g]/Y[g][:,None])
dd,ii=nd.distance_transform_edt(~cov,return_indices=True)
for a,p in zip(out,ps): a=np.where((dd<=5)[...,None],a[ii[0],ii[1]],0); Image.fromarray((np.sqrt(np.clip(a,0,1))*255+.5).astype(np.uint8)).save(f'{R}/public/lm/{lm}_{p}.webp',lossless=True,quality=100,method=5)
k=0
for p,M,N3 in doors:
    P=acc(p['attributes']['POSITION'])@M[:3,:3].T+M[:3,3]; Q=acc(p['attributes']['NORMAL'])@N3.T; Q/=np.linalg.norm(Q,axis=1,keepdims=True)+1e-9; L=tr.query_ball_point(P,1.3,workers=-1)
    for q,o in enumerate(out):
        nm=f'COLOR_{q}'; 
        if nm not in p['attributes']: continue
        c=acc(p['attributes'][nm],True); mx=np.iinfo(c.dtype).max if c.dtype.kind!='f' else 1; oc=o[cy,cx]
        for i,l in enumerate(L):
            if not l: continue
            l=np.array(l[::max(1,len(l)//400)]); s=NC_[l]@Q[i]; l=l[s>.6]
            if len(l)<4: continue
            t=oc[l]; t=np.sqrt(t[t.mean(-1)>=np.median(t.mean(-1))].mean(0))*.94; cur=c[i,:3]/mx
            if cur.mean()<t.mean()*.9: c[i,:3]=np.clip(t*mx+(.5 if mx>1 else 0),0,mx); k+=1
# recesses whose panels only have corners in the dark: x0,y0,z0,x1,y1,z1,bottom,top (game axes) sets a floor under their light
for q in sys.argv[4:]:
    x0,y0,z0,x1,y1,z1,lo,hi=map(float,q.split(','))
    for i,n in enumerate(J['nodes']):
        if 'mesh' not in n: continue
        M=world(i)
        for p in J['meshes'][n['mesh']]['primitives']:
            if 'COLOR_0' not in p['attributes']: continue
            P=acc(p['attributes']['POSITION'])@M[:3,:3].T+M[:3,3]; m=((P>=[x0,y0,z0])&(P<=[x1,y1,z1])).all(1)
            if not m.any(): continue
            c=acc(p['attributes']['COLOR_0'],True); mx=np.iinfo(c.dtype).max if c.dtype.kind!='f' else 1; v=(lo+(hi-lo)*((P[:,1]-y0)/(y1-y0)))[:,None]*np.array([.96,.98,1.0]); c[m,:3]=np.maximum(c[m,:3],np.clip(v[m]*mx,0,mx)); k+=int(m.sum())
if k: open(f,'wb').write(b)
print('doors',len(doors),'corners relit',k,'done',round(time.time()-t0,1),'s')
