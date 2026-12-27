"""holes.py MODEL[,MODEL..] ROOMS.json   looks for places where a room is open to the outside. From many points in every room rays go out in all directions through raw/*.glb;
faces seen from behind are not drawn by the game, so a ray passes them. What meets nothing at all, and no glass on its way, is a hole. OWN=1 leaves the other rooms away. ROOMS: {name:[x0,x1,y0,y1,z0,z1]} in the game's axes"""
import sys,os,json,struct,numpy as np
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); CT={5126:('<f4',4),5123:('<u2',2),5121:('u1',1),5125:('<u4',4),5120:('i1',1),5122:('<i2',2)}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
PV=[];TR=[];MT=[];OW=[];nv=0
for mdl in sys.argv[1].split(','):
    b=open(f'{R}/raw/{mdl}.glb','rb').read(); l=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+l]); B=b[28+l:]
    def acc(i):
        a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; t,s=CT[a['componentType']]; n=NC[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',0) or s*n
        return np.ndarray((a['count'],n),np.dtype(t),B,o,(st,s)).copy()
    def mat(n):
        if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
        M=np.eye(4); x,y,z,w=n.get('rotation',[0,0,0,1]); M[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])@np.diag(n.get('scale',[1,1,1])); M[:3,3]=n.get('translation',[0,0,0]); return M
    par={c:i for i,n in enumerate(J['nodes']) for c in n.get('children',[])}
    def world(i): return (world(par[i]) if i in par else np.eye(4))@mat(J['nodes'][i])
    for i,n in enumerate(J['nodes']):
        nm=n.get('name','')
        if 'mesh' not in n or nm.startswith('COL'): continue
        M=world(i)
        for p in J['meshes'][n['mesh']]['primitives']:
            m=J['materials'][p['material']] if 'material' in p else {}; P=acc(p['attributes']['POSITION'])@M[:3,:3].T+M[:3,3]; I=acc(p['indices']).astype(int).reshape(-1,3); PV.append(P); TR.append(I+nv); nv+=len(P); MT+=[2 if m.get('name','').startswith('GLASS') else 1 if m.get('name','').split('#')[0] in('corn','drygrass','corrugated') or m.get('name','').startswith(('CARD','HAIR')) else 0]*len(I); OW+=[nm+'/'+m.get('name','')]*len(I)
P=np.concatenate(PV); T=np.concatenate(TR); T3=P[T]; NN=np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0]); OW_=np.array([o.split('/')[0] for o in OW]); own=os.environ.get('OWN'); T0,MT0,OW0,NN0=T,np.array(MT),np.array(OW),NN; print('triangles',len(T),flush=True)
if not own: tree=BVHTree.FromPolygons(P.tolist(),T.tolist())
N=int(os.environ.get('RAYS',1600)); k=np.arange(N)+.5; ph=np.arccos(1-2*k/N); th=np.pi*(1+5**.5)*k; D=np.stack([np.cos(th)*np.sin(ph),np.cos(ph),np.sin(th)*np.sin(ph)],1)
for nm,(x0,x1,y0,y1,z0,z1) in json.load(open(sys.argv[2])).items():
    out=[]; tot=0
    if own: # only what the game shows from here for certain: this room, whatever is no room at all (doors, moving parts, hull)
        kp=np.array([bool(o[:2] not in('R_','F_') or o[2:] in(nm.split('+'))) for o in OW_]); T=T0[kp]; MT=MT0[kp]; OW=OW0[kp]; NN=NN0[kp]; tree=BVHTree.FromPolygons(P.tolist(),T.tolist())
    for fx in(.12,.5,.88):
        for fz in(.07,.36,.64,.93):
            for h in(.35,1.65,min(y1-y0-.3,3.4)):
                o=V((x0+(x1-x0)*fx,y0+h,z0+(z1-z0)*fz))
                for d in D:
                    q=o.copy(); w=V(d); tot+=1; g=False; last=None; fst=None
                    for _ in range(40):
                        c,_n,i,dist=tree.ray_cast(q,w)
                        if c is None: 
                            if not g and last is not None: out.append((*fst,OW[fi],*o))
                            elif not g: out.append((*(o+w*3),'nothing',*o))
                            break
                        if MT[i]==2: g=True
                        if MT[i] or NN[i]@d<0: 
                            break
                        q=c+w*1e-4; last=c
                        if fst is None: fst=c; fi=i
    if out:
        A=np.array([[*a[:3]] for a in out]); key=np.round(A/.8).astype(int); u,inv,cn=np.unique(key,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel(); print(f'{nm}: {len(out)} of {tot} rays get out'); 
        for j in np.argsort(-cn)[:7]: s=A[inv==j]; w=[out[a] for a in np.nonzero(inv==j)[0]]; print('    ',cn[j],'near',s.mean(0).round(1),'past the back of',max(set(x[3] for x in w),key=[x[3] for x in w].count),' seen from',np.round(w[0][4:],1))
    else: print(nm+': closed')
