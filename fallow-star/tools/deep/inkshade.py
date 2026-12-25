"""inkshade.py raw/x.glb ... : is the baked shade under a printed label darker than round about it? (labels must not throw shade on what they are printed on)"""
import sys,json,struct,numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def load(p):
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[28+n:]
    def acc(i):
        a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); t=np.dtype(CT[a['componentType']]); c=NC[a['type']]; st=v.get('byteStride',0) or t.itemsize*c
        r=np.ndarray((a['count'],c),t,B,o,(st,t.itemsize)).astype(np.float64); return r/np.iinfo(t).max if a.get('normalized') else r
    return J,acc
def mat(n):
    if 'matrix' in n: return np.array(n['matrix']).reshape(4,4).T
    M=np.eye(4); q=n.get('rotation',[0,0,0,1]); x,y,z,w=q; R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]); M[:3,:3]=R*np.array(n.get('scale',[1,1,1])); M[:3,3]=n.get('translation',[0,0,0]); return M
for p in sys.argv[1:]:
    try: J,acc=load(p)
    except Exception as e: print(p,'?',e); continue
    ink=[]; host=[]; root=[0]
    def walk(i,M,top):
        n=J['nodes'][i]; W=M@mat(n)
        if 'mesh' in n:
            for q in J['meshes'][n['mesh']]['primitives']:
                nm=J['materials'][q['material']]['name'] if 'material' in q else ''; P=(np.c_[acc(q['attributes']['POSITION']),np.ones(J['accessors'][q['attributes']['POSITION']]['count'])]@W.T)[:,:3]; N=acc(q['attributes']['NORMAL'])@W[:3,:3].T if 'NORMAL' in q['attributes'] else None
                if nm.startswith('DECAL'): ink.append((nm,P,N,top))
                elif 'COLOR_0' in q['attributes'] and not nm.startswith(('GLASS','EMIT')): host.append((P,N,acc(q['attributes']['COLOR_0'])[:,0],top))
        for c in n.get('children',[]): walk(c,W,top)
    for i in J['scenes'][0]['nodes']: walk(i,np.eye(4),i)
    out=[]
    for nm,P,N,top in ink:
        # one decal material may hold several patches: every patch by its own connected bit is too much here, so by cells
        n=N.mean(0); l=np.linalg.norm(n)
        if l<.3: continue
        n/=l; c=P.mean(0); Q=P-c; u,s,v=np.linalg.svd(Q-np.outer(Q@n,n),full_matrices=False); a,b=v[0],v[1]; ea=np.abs(Q@a).max(); eb=max(np.abs(Q@b).max(),1e-4); I=[];O=[]
        for HP,HN,C,ht in host:
            if ht!=top: continue
            D=HP-c; h=D@n; x=np.abs(D@a)/ea; y=np.abs(D@b)/eb; f=(HN@n>.6)&(np.abs(h)<.25*eb+.004); i=f&(x<.8)&(y<.8); o=f&~((x<1.25)&(y<1.4))&(x<2)&(y<2.6); I+=list(C[i]); O+=list(C[o])
        if len(I)>3 and len(O)>3: out.append((np.median(I)/max(.02,np.median(O)),nm,len(I),round(float(np.median(I)),2),round(float(np.median(O)),2)))
    out.sort(); bad=[o for o in out if o[0]<.85]
    if ink: print(p.split('/')[-1],'labels',len(ink),'measured',len(out),'dark',len(bad),' '.join(f'{o[1][:26]} {o[3]}/{o[4]}' for o in bad[:4]))
