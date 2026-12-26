"""A bed of small growing things for the deep places: many kinds, one atlas. Used by flora_lyra.py; the same way of working as flora.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from limbs import *
import kit
class Garden(Beast):
    def __init__(s,name): super().__init__(name); s.kinds=[]; s.kid=[]; s.cur=None; s.off={}
    def kind(s,k): s.cur=k; s.kinds.append(k); i=len(s.kinds)-1; s.off[k]=np.array([(i%5)*9.,(i//5)*9.,0.]); s.at=len(s.parts); return s
    def sheet(s,part,P,th,w=None,dens=1.,st=None): # one skin, seen from both sides: a leaf thinned as two would cut through itself
        P=np.asarray(P,float); a,b_=P.shape[:2]; n=unit(np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0))); q=np.arange(a*b_).reshape(a,b_); t=np.concatenate([np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[1:,:-1]],-1).reshape(-1,3)]); A=P.reshape(-1,3); u,v_=np.meshgrid(np.linspace(0,1,b_),np.linspace(0,1,a)); sv=np.stack([u,v_],-1).reshape(-1,2) if st is None else np.asarray(st).reshape(-1,2); ok=np.linalg.norm(np.cross(A[t[:,1]]-A[t[:,0]],A[t[:,2]]-A[t[:,0]]),axis=1)>1e-12
        return s.add(part,A,t[ok],n.reshape(-1,3),sv,w,dens)
    def close(s):
        for p in s.parts[s.at:]: p['kind']=s.cur
    def seat(s):
        for p in s.parts: p['v']=p['v']+s.off[p['kind']]
    def split(s,ao):
        s.seat(); 
    def export(s):
        kit._ORI[0]=True; o=s.o; me=o.data; ca=me.color_attributes['Col']; c=np.empty(len(me.loops)*4,F); ca.data.foreach_get('color',c); c=c.reshape(-1,3,4); n=np.concatenate([np.full(len(p['f']),s.kinds.index(p['kind'])) for p in s.parts]); objs=[]
        for i,k in enumerate(s.kinds):
            m=n==i; f=s.f[m]; u,inv=np.unique(f,return_inverse=True); f=inv.reshape(-1,3); q=bpy.data.meshes.new('G_'+k); q.from_pydata((s.v[u]-s.off[k]).tolist(),[],f.tolist()); q.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); uv=q.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',s.uv[m].ravel()); a=q.color_attributes.new('Col','BYTE_COLOR','CORNER'); a.data.foreach_set('color',c[m].ravel()); q.color_attributes.active_color=a; q.update(); q.normals_split_custom_set_from_vertices(s.n[u].tolist()); ob=bpy.data.objects.new('G_'+k,q); q.materials.append(o.data.materials[0]); bpy.context.scene.collection.objects.link(ob); objs.append(ob); print('   ',k,len(f),'tris',np.round(s.v[u].max(0)-s.v[u].min(0),2))
        for x in list(bpy.data.objects):
            if x not in objs: bpy.data.objects.remove(x)
        for m in bpy.data.materials: m.use_nodes=False
        p=f'{kit.MOD}/b_{s.name}.glb'; bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',export_yup=True,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_normals=True); print('EXPORT',s.name,round(os.path.getsize(p)/1e6,2),'MB',len(s.f),'tris')
A2=lambda a:np.array([math.cos(a),math.sin(a),0.])
b=None; rg=None
def start(name,seed):
    global b,rg
    b=Garden(name); b.bone('root',(0,0,0),(0,0,1)); rg=np.random.default_rng(seed); return b,rg
def leaf(part,p,d,up,L,Wd,curl=.3,rows=12,cols=5,wav=.1,th=.006,fr=3.,taper=.8,cup=.2): # a strap from p along d, bending towards up
    v=np.linspace(0,1,rows)[:,None]; q=np.linspace(-1,1,cols)[None]; d=unit(np.array(d,float)); up=unit(np.array(up,float)-d*np.dot(up,d)); sd=np.cross(d,up); sg=1. if curl>=0 else -1.; curl=max(abs(curl),1e-3); C=np.array(p,float)+d*L*(np.sin(v*curl)/curl)+sg*up*L*(1-np.cos(v*curl))/curl; curl*=sg; w=Wd*np.sin(np.clip(v*(1-.04)+.05,0,1)*pi*taper+.05*0)**.6*(1-.3*v); n=unit(up-d*v*curl*.5); P=C[:,None]+sd*(q*w)[...,None]+n[:,None]*((cup*w*q*q+wav*w*np.sin(v*fr*6.283+q*1.2))[...,None]); b.sheet(part,P,th*np.ones_like(w*q),'root',1.,np.stack(np.broadcast_arrays(np.abs(q),v),-1))
def rock(part,c,r,seed,sq=(1,1,.7),h=.16,tris=420,rough=.18,cut=5):
    r_=np.random.default_rng(seed); Nn=unit(r_.normal(0,1,(cut,3))); D=r*r_.uniform(.62,.95,cut); c=np.array(c,float)
    def f(x,y,z):
        X,Y,Z=(x-c[0])/sq[0],(y-c[1])/sq[1],(z-c[2])/sq[2]; d=np.sqrt(X*X+Y*Y+Z*Z)-r
        for i in range(cut): d=smax(d,X*Nn[i,0]+Y*Nn[i,1]+Z*Nn[i,2]-D[i],r*.10)
        return d+rough*r*.5*noise(x/r,y/r,z/r,1.6,seed)+rough*r*.18*noise(x/r,y/r,z/r,4.5,seed+1)
    R=r*1.25; b.sculpt(part,f,tuple(c-R*np.array(sq)-.02),tuple(c+R*np.array(sq)+.02),max(r*h,.012),tris,w='root')
class Shade:
    """what a painter needs: places in the plant's own measure, noises, and K to lay a colour on one part"""
    def __init__(q,T):
        P=T.p.copy(); kd=np.concatenate([np.full(len(p['v']),b.kinds.index(p['kind'])) for p in b.parts])[b.f[b.fid[T.m]][:,0]]; P=P-np.array([b.off[k] for k in b.kinds],F)[kd]; T.p=P; q.T=T; q.P=P; q.s,q.t=T.s,T.t; q.big=fbm(P,2.2,3); q.med=fbm(P,8,5); q.fine=fbm(P,34,7,4); q.d1,q.d2,q.ci=cell(P,30,3); q.g1,q.g2,q.gi=cell(P,75,13); q.wr=ridged(P,14,21,4); q.z=P[:,2]; q.c=np.broadcast_to(hx('808080'),(len(P),3)).copy(); q.h=.0012*q.fine; q.ro=np.full(len(P),.55,F); q.em=0*q.h; q.tr=0*q.h
    def B(q,x): return np.broadcast_to(hx(x),(len(q.P),3)).copy()
    def K(q,n,col,hh=None,r=None,e=None,tr=None):
        m=q.T.is_(n); col=q.B(col) if isinstance(col,str) else col; q.c[m]=col[m]
        for a,v in((q.h,hh),(q.ro,r),(q.em,e),(q.tr,tr)):
            if v is not None: a[m]=np.broadcast_to(np.asarray(v,F),q.h.shape)[m]
    def out(q): return q.c,q.h,q.ro,q.em,q.tr
def _rig(ao): # shade only: no bones
    o=b.o; me=o.data; mt=bpy.data.materials.new('SKIN_'+b.name); mt.use_nodes=True; me.materials.append(mt); kit._ORI[0]=True; o2=o.copy(); o2.data=o.data.copy(); o2.data.flip_normals(); bpy.context.scene.collection.objects.link(o2); L_=[]
    for q,hid in((o2,o),(o,o2)): # one skin has two sides: each is measured, the lighter counts
        hid.hide_render=True; q.hide_render=False; kit.bake_ao([q],20,ao); m_=q.data; ca=m_.color_attributes.get('Col'); c=np.ones(len(m_.loops)*4,F); ca.data.foreach_get('color',c); vi=np.empty(len(m_.loops),int); m_.loops.foreach_get('vertex_index',vi); L_.append(np.bincount(vi,c[::4],len(m_.vertices))/np.maximum(np.bincount(vi,minlength=len(m_.vertices)),1))
    bpy.data.objects.remove(o2); o.hide_render=False; ca=me.color_attributes.get('Col'); c=c.reshape(-1,4); c[:,0]=np.maximum(L_[0],L_[1])[vi]; c[:,1]=np.clip(b.st[b.f.ravel(),0],0,1); c[:,2]=np.clip(b.st[b.f.ravel(),1],0,1); c[:,3]=1; ca.data.foreach_set('color',c.astype(F).ravel()); me.color_attributes.active_color=ca
def done(paint,sky=(.14,.20,.20)):
    look='look' in sys.argv; b.seat(); b.rig=_rig; b.finish(paint,size=1024 if look else 2048,ao=.35)
    if 'nolook' not in sys.argv:
        sh=[]
        for k in b.kinds: p=np.concatenate([q['v'] for q in b.parts if q['kind']==k]); lo,hi=p.min(0),p.max(0); m=(lo+hi)/2; r=float(np.linalg.norm(hi-lo))*.5; sh.append((tuple(m+np.array([.62,.85,.34])*r*2.4),tuple(m),45))
        b.look(sh,res=(420,400),samples=14,sky=sky,sky_e=1.5); I=[Image.open(f'{S}bz_{b.name}{i}.jpg') for i in range(len(sh))]; w=Image.new('RGB',(420*5,400*(-(-len(I)//5)))); [w.paste(m,((i%5)*420,(i//5)*400)) for i,m in enumerate(I)]; w.save(S+f'beast_{b.name}.jpg',quality=88)
    if not look: b.export()
