"""metalfix.py MODEL   gives polished metals in raw/MODEL.glb the light of what surrounds them
A full metal has no diffuse part, so the light bake leaves it black. Every such vertex takes the light of its nearest neighbours that face the same way."""
import sys,os,json,struct
import numpy as np
from scipy.spatial import cKDTree
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); f=f'{R}/raw/{sys.argv[1]}.glb'; b=bytearray(open(f,'rb').read()); jl=struct.unpack_from('<I',b,12)[0]; J=json.loads(bytes(b[20:20+jl])); B=20+jl+8
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def acc(i):
    a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; dt=np.dtype(CT[a['componentType']]); n=NC[a['type']]; return np.ndarray((a['count'],n),dt,b,B+v.get('byteOffset',0)+a.get('byteOffset',0),(v.get('byteStride') or dt.itemsize*n,dt.itemsize))
def mat(n):
    if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
    M=np.eye(4); x,y,z,w=n.get('rotation',[0,0,0,1]); M[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])@np.diag(n.get('scale',[1,1,1])); M[:3,3]=n.get('translation',[0,0,0]); return M
W={}; par={c:i for i,n in enumerate(J['nodes']) for c in n.get('children',[])}
def world(i):
    if i not in W: W[i]=(world(par[i]) if i in par else np.eye(4))@mat(J['nodes'][i])
    return W[i]
good=[];bad=[]
for i,n in enumerate(J['nodes']):
    if 'mesh' not in n: continue
    for p in J['meshes'][n['mesh']]['primitives']:
        A=p['attributes']; K=[k for k in('COLOR_0','COLOR_1') if k in A]
        if not K: continue
        m=J['materials'][p['material']]['name'] if 'material' in p else ''; M=world(i); P=acc(A['POSITION'])@M[:3,:3].T+M[:3,3]; N=acc(A['NORMAL'])@M[:3,:3].T; C=[acc(A[k]) for k in K]; q=m.split('_'); mx=np.iinfo(C[0].dtype).max if C[0].dtype.kind!='f' else 1.
        dark=all(float(c[:,:3].mean())/mx<.02 for c in C); metal=m.startswith('PLAIN') and len(q)>3 and q[3] in('1','1.')
        (bad if metal and dark else good).append((P,N,C,mx,m,n.get('name')))
if not bad: print(sys.argv[1],'no black metals'); sys.exit()
nc=min(len(g[2]) for g in good); GP=np.concatenate([g[0][::2] for g in good]); GN=np.concatenate([g[1][::2] for g in good]); GC=[np.concatenate([g[2][k][::2,:3]/g[3] for g in good]) for k in range(nc)]; s=sum(GC).sum(1)>.05; GP,GN=GP[s],GN[s]; GC=[c[s] for c in GC]; T=cKDTree(GP)
for P,N,C,mx,m,nm in bad:
    d,ix=T.query(P,48); w=np.exp(-d/.35)*(.08+np.clip((GN[ix]*N[:,None]).sum(2),0,1)); w/=w.sum(1,keepdims=True)+1e-9
    for k in range(min(nc,len(C))): c=np.sqrt((GC[k][ix]**2*w[...,None]).sum(1)); C[k][:,:3]=(c*mx).round() if C[k].dtype.kind!='f' else c
    print(' ',nm,m,len(P),'light',round(float(c.mean()),3))
open(f,'wb').write(b); print(sys.argv[1],len(bad),'black metals lit')
