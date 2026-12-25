"""facing.py raw/x.glb ... : which pieces of a model show their inside? The game does not draw the back of a face. Closed pieces by their volume, open ones by looking out from both sides, at the piece's own scale."""
import sys,math,random,numpy as np
_a=sys.argv[1:]; sys.argv=['x']; import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'inkshade.py')).read().split('for p in sys.argv')[0])
import bpy; from mathutils import Vector as V; from mathutils.bvhtree import BVHTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
D_=[]
for i in range(12): z=math.sqrt((i+.5)/12); a=i*2.39996; r=math.sqrt(1-z*z); D_.append((r*math.cos(a),r*math.sin(a),z))
def vote(bv,P,N,L,rn): # +1: the side the face looks to is the open one
    s=[0.,0.]
    for c,n in zip(P,N):
        n=V(n); c=V(c); q=n.to_track_quat('Z','Y').to_matrix(); e=max(1e-4,L*2e-4)
        for k,sg in((0,1),(1,-1)):
            for d in D_:
                w=q@V(d)*sg; h=bv.ray_cast(c+n*sg*e+w*e,w,L*4); s[k]+=min(h[3],L)/L if h[3] is not None else 1.5
    return s
def check(path,share=.004):
    J,acc=load(path); out=[]
    def walk(i,M,top,name):
        n=J['nodes'][i]; W=M@mat(n)
        if 'mesh' in n and not n['name'].startswith('COL'):
            for q in J['meshes'][n['mesh']]['primitives']:
                nm=J['materials'][q['material']]['name'] if 'material' in q else ''
                if nm.startswith(('GLASS','ICE','DECAL','CARD','EMIT','SCR')) : continue
                P=(np.c_[acc(q['attributes']['POSITION']),np.ones(J['accessors'][q['attributes']['POSITION']]['count'])]@W.T)[:,:3]; I=acc(q['indices']).astype(np.int64).reshape(-1,3); G.setdefault(top,[]).append((n['name'],nm,P,I if np.linalg.det(W[:3,:3])>0 else I[:,::-1]))
        for c in n.get('children',[]): walk(c,W,top,name)
    G={}
    for i in J['scenes'][0]['nodes']: walk(i,np.eye(4),i,J['nodes'][i]['name'])
    for top,L in G.items():
        k=0; PP=[];II=[]
        for _,_,P,I in L: PP.append(P); II.append(I+k); k+=len(P)
        PA=np.concatenate(PP); IA=np.concatenate(II); o=PA.mean(0); PA=PA-o; bv=BVHTree.FromPolygons(PA.tolist(),IA.tolist(),all_triangles=True); T=np.linalg.norm(np.cross(PA[IA[:,1]]-PA[IA[:,0]],PA[IA[:,2]]-PA[IA[:,0]]),axis=1).sum()/2; rn=random.Random(3)
        for nm,m,P,I in L:
            P=P-o; sz=np.ptp(P,axis=0).max()+1e-9; key=np.round(P/sz*2e5).astype(np.int64); _,w=np.unique(key,axis=0,return_inverse=True); w=w.reshape(-1); J_=w[I]; ok=(J_[:,0]!=J_[:,1])&(J_[:,1]!=J_[:,2])&(J_[:,0]!=J_[:,2]); J_=J_[ok]; I=I[ok]
            if not len(I): continue
            nv=w.max()+1; e=np.concatenate([J_[:,[0,1]],J_[:,[1,2]],J_[:,[2,0]]]); _,lab=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(nv,nv)),directed=False); fl=lab[J_[:,0]]
            es=np.sort(e,1); u,inv,ct=np.unique(es[:,0]*nv+es[:,1],return_inverse=True,return_counts=True); op=np.zeros(lab.max()+1,bool); op[lab[es[ct[inv.reshape(-1)]!=2][:,0]]]=True; ci=ct[inv.reshape(-1)]; el=lab[es[:,0]]; pair=np.bincount(el[ci>=4],minlength=len(op))>.4*np.bincount(el,minlength=len(op)) # two sheets back to back, joined by the weld
            a,b,c=P[I[:,0]],P[I[:,1]],P[I[:,2]]; cr=np.cross(b-a,c-a); ar=np.linalg.norm(cr,axis=1)/2; A=np.bincount(fl,ar,minlength=len(op)); ce=(a+b+c)/3; cen=np.stack([np.bincount(fl,ce[:,i]*ar,minlength=len(op))/np.maximum(A,1e-12) for i in range(3)],1); vol=np.bincount(fl,((ce-cen[fl])*cr).sum(1)/6,minlength=len(op))
            for i in np.nonzero(A>share*T)[0]:
                if pair[i]: continue
                f=np.nonzero(fl==i)[0]; size=np.ptp(P[I[f]].reshape(-1,3),axis=0).max()
                if not op[i]:
                    if vol[i]<-1e-5*size**3: out.append((A[i]/T,J['nodes'][top]['name'],nm,m,'closed, inside out',size,A[i]))
                    continue
                pk=rn.choices(list(f),weights=list(ar[f]),k=18); g=[j for j in pk if ar[j]>1e-10]; s=vote(bv,ce[g],cr[g]/(2*ar[g][:,None]),size*.6,rn)
                if s[1]>s[0]*1.25: out.append((A[i]/T,J['nodes'][top]['name'],nm,m,'open, %.2f against %.2f'%(s[0]/len(g)/12,s[1]/len(g)/12),size,A[i]))
    out.sort(key=lambda o:-o[0]); print('==',path.split('/')[-1],len(out)); [print('  %5.1f %%  %-14s %-22s %-26s %s  size %.2f'%(o[0]*100,o[1][:14],o[2][:22],o[3][:26],o[4],o[5])) for o in out[:int(os.environ.get('N',8))]]
for p in _a:
    try: check(p)
    except Exception as e: print('==',p,'?',type(e).__name__,e)
