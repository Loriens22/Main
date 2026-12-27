"""lmcalm.py MODEL LIGHTMAP PASS[,PASS] [edges]   takes the stains out of light that is baked already: raw/MODEL.glb says where every texel of public/lm/LIGHTMAP_PASS.webp lies in the
room, calm.py evens the light out along the surface. Once per bake; no new samples, no change to the model.
`edges`: only the borders of the islands"""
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
from calm import calm,edges
for p,a in zip(ps,im):
    q=edges(a,cov) if 'edges' in sys.argv else calm(a,cov,pos,nor); f=f'{R}/public/lm/{lm}_{p}.webp'; e=np.sqrt(np.clip(q,0,1)); d=np.abs(e-np.sqrt(a))[cov]; Image.fromarray((e*255+.5).astype(np.uint8)).save(f,lossless=True,quality=100,method=5); print('CALM',f[-24:],'moved by',(d.mean()*255).round(2),'of 255, at most',(d.max()*255).round(0),round(time.time()-t0,1),'s',flush=True)
