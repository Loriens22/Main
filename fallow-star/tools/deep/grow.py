"""Things that grew: skins swept, spun, spread or sculpted with numpy, painted at run time by src/deep/live.ts. Works on the bench of bigkit: L(name), then G(name) for what grew and P(name) for what was made by somebody.
Corner colours: hollow light, how far along (first colour to second), how free to sway"""
from bigkit import *
import math, kit
F_=np.float64; unit=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12); Zu=np.array([0,0,1.]); A2=lambda a:np.array([math.cos(a),math.sin(a),0.]); lerp=lambda a,b,t:a+(b-a)*t
TL=dict(loam=3.6,bark=5.,moss=3.2,ly=5.,gill=6.,resin=5.,felt=3.4,litter=4.,leaf=9.,wood=6.,fluff=3.2,mould=4.,petal=8.,tallow=6.)
AVG={}
def live(name): # how it looks on the bench: the right picture and something like the right colour
    q=name.split('_'); m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); K=nt.links; rgb=lambda h:tuple((int(h[i:i+2],16)/255)**2.2 for i in(0,2,4))+(1,)
    f=f'{TEX}/g_d_{q[1]}_a.webp' if not q[1].startswith('ly') else f'{TEX}/g_ly_teal_a.webp'
    if q[1] not in AVG:
        from PIL import Image; a=np.asarray(Image.open(f).convert('RGBA'),float)/255; h,w=a.shape[:2]; c=a[:,:w//2,:3] if w>h else a[...,:3]; AVG[q[1]]=(c**2.2).reshape(-1,3).mean(0)@[.3,.5,.2]; o=f'{S}bench_{q[1]}.png'; Image.fromarray((c*255).astype(np.uint8)).save(o)
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{S}bench_{q[1]}.png',check_existing=True); bw=nt.nodes.new('ShaderNodeRGBToBW'); K.new(t.outputs[0],bw.inputs[0]); dv=nt.nodes.new('ShaderNodeMath'); dv.operation='MULTIPLY'; dv.inputs[1].default_value=1/max(AVG[q[1]],.01); K.new(bw.outputs[0],dv.inputs[0])
    at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='gr'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=rgb(q[2]); mx.inputs[7].default_value=rgb(q[3]); K.new(at.outputs['Fac'],mx.inputs[0]); mu=nt.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; K.new(mx.outputs[2],mu.inputs[6]); K.new(dv.outputs[0],mu.inputs[7]); K.new(mu.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.5; g=float(q[5]) if len(q)>5 else 0; b.inputs['Emission Color'].default_value=rgb(q[4]); b.inputs['Emission Strength'].default_value=g*.5; return m
S='/tmp/claude-0/s/694743953794/scratchpad/'
_mat=kit.mat
def mat2(name,*a,**k):
    if not name.startswith('LIVE_'): return _mat(name,*a,**k)
    if name not in kit.MATS: kit.MATS[name]=live(name)
    return kit.MATS[name]
kit.mat=mat2
class _B: # stands in for a bmesh, so that the bench treats it as it treats the rest
    def __init__(s): s.faces=[]
class Grown:
    def __init__(s,name,o=(0,0,0),rot=(0,0,0)): s.name=name; s.parent=ALL[CUR[0]][0]; s.origin=o; s.rot=rot; s.P=[]; s.bm=_B(); s.stack=[(np.eye(3),np.zeros(3))]; ALL[CUR[0]][1].append(s)
    def at(s,x=0,y=0,z=0,rx=0,ry=0,rz=0,sc=1.):
        class C:
            def __enter__(c): R0,t0=s.stack[-1]; R=np.array(Euler((rx,ry,rz)).to_matrix())*sc; s.stack.append((R0@R,t0+R0@np.array([x,y,z],float))); return s
            def __exit__(c,*a): s.stack.pop()
        return C()
    def raw(s,m,Q,t,n,uv,g,f):
        R,o=s.stack[-1]; Q=np.asarray(Q,float).reshape(-1,3)@R.T+o; n=unit(np.asarray(n,float).reshape(-1,3)@R.T); k=len(Q); tl=TL.get(m.split('_')[1],4.) if m.startswith('LIVE') else TILE.get(m.split('#')[0].split('@')[0],2.); s.P.append((m,Q,np.asarray(t),n,np.asarray(uv,float).reshape(-1,2)/tl,np.broadcast_to(np.asarray(g,float),(k,)) if np.ndim(g)<1 else np.asarray(g,float).ravel(),np.broadcast_to(np.asarray(f,float),(k,)) if np.ndim(f)<1 else np.asarray(f,float).ravel())); s.bm.faces.append(1)
    def grid(s,m,P,uv=None,g=0.,f=0.,wrap=False,flip=False,out=None):
        """P (rows, cols, 3). uv in metres. g, f: along, free. out: a point the skin looks away from"""
        P=np.asarray(P,float); a,b=P.shape[:2]; q=np.arange(a*b).reshape(a,b); t=np.concatenate([np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[1:,:-1]],-1).reshape(-1,3)]); du=np.gradient(P,axis=1)
        if wrap: du[:,0]=du[:,-1]=(P[:,1]-P[:,-2])*.5
        n=np.cross(du,np.gradient(P,axis=0)); L=np.linalg.norm(n,axis=-1)
        for r_ in(0,-1): # a pole takes the direction of its ring
            if L[r_].max()<1e-7: n[r_]=n[1 if r_==0 else -2].mean(0)
        n=unit(n+1e-15)
        if uv is None: w=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=2).max(1))]); u=np.linalg.norm(np.diff(P,axis=1),axis=2).max(0); u=np.concatenate([[0],np.cumsum(u)]); uv=np.stack(np.meshgrid(u,w),-1)
        if out is not None:
            o=np.asarray(out,float); flip=float(np.sum(n*(P-o)))<0
        if flip: n=-n; t=t[:,::-1]
        Q=P.reshape(-1,3); ar=np.linalg.norm(np.cross(Q[t[:,1]]-Q[t[:,0]],Q[t[:,2]]-Q[t[:,0]]),axis=1); B=lambda x:np.broadcast_to(x,(a,b)).ravel(); s.raw(m,Q,t[ar>1e-9],n,uv,B(g),B(f)); return s
    def tube(s,m,C,r,k=12,g=(0,0),f=(0,0),up=(0,1,0),bump=None,cap=0):
        """a stem along C. r: radius per point, or fn(t,theta). g,f: from, to. cap 1 rounds the far end off, 2 both"""
        C=np.asarray(C,float); n=len(C); T=unit(np.gradient(C,axis=0)); e=np.array(up,float); e=np.cross(T[0],[.31,.17,.9]) if abs(np.dot(unit(e),T[0]))>.95 else e; E=[]
        for i in range(n): e=unit(e-T[i]*np.dot(e,T[i])); E.append(e)
        E=np.array(E); B_=np.cross(T,E); th=np.linspace(0,2*pi,k+1); tt=np.linspace(0,1,n); R=np.stack([np.broadcast_to(r(tt[i],th),k+1) for i in range(n)]) if callable(r) else np.broadcast_to(np.asarray(r,float).reshape(-1,1) if np.ndim(r) else r,(n,k+1)).copy(); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); ga=lerp(g[0],g[1],tt); fa=lerp(f[0],f[1],tt)
        if cap:
            def end(i,sg):
                q=float(R[i].mean()); return [C[i]+sg*T[i]*q*x for x in(.45,.80,1.)],[R[i]*y for y in(.88,.55,.0)],[E[i]]*3,[B_[i]]*3
            c1,r1,e1,b1=end(-1,1); C=np.vstack([C,c1]); R=np.vstack([R,r1]); E=np.vstack([E,e1]); B_=np.vstack([B_,b1]); L=np.r_[L,L[-1]+np.array([.45,.8,1.])*float(R[-4].mean())]; ga=np.r_[ga,[ga[-1]]*3]; fa=np.r_[fa,[fa[-1]]*3]
            if cap>1: c1,r1,e1,b1=end(0,-1); C=np.vstack([c1[::-1],C]); R=np.vstack([r1[::-1],R]); E=np.vstack([e1,E]); B_=np.vstack([b1,B_]); L=np.r_[L[0]-np.array([1.,.8,.45])*float(R[3].mean()),L]; ga=np.r_[[ga[0]]*3,ga]; fa=np.r_[[fa[0]]*3,fa]
        P=C[:,None]+R[...,None]*(E[:,None]*np.cos(th)[None,:,None]+B_[:,None]*np.sin(th)[None,:,None]); mean=max(.05,float(np.median(R))); tl=TL.get(m.split('_')[1],4.) if m.startswith('LIVE') else 2.; w=max(1,round(2*pi*mean/tl))*tl; uv=np.stack([np.broadcast_to(th/2/pi*w,P.shape[:2]),np.broadcast_to(L[:,None],P.shape[:2])],-1); return s.grid(m,P,uv,ga[:,None],fa[:,None],wrap=True,out=None)
    def spin(s,m,prof,k=32,g=None,f=0.,lobe=None,c=(0,0,0),a0=0.,a1=2*pi,d=(0,0,1),inside=False):
        """a profile (radius, along) turned round d; lobe(theta, t) multiplies the radius and may return (mul, add along)"""
        d=unit(np.array(d,float)); e=unit(np.cross(d,[0,0,1.]) if abs(d[2])<.95 else np.cross(d,[0,1.,0])); h=np.cross(d,e); pr=np.array(prof,float); n=len(pr); th=np.linspace(a0,a1,k+1); t=np.linspace(0,1,n); Rr=pr[:,:1]*np.ones((1,k+1)); H=pr[:,1:2]*np.ones((1,k+1))
        if lobe is not None:
            for i in range(n):
                q=lobe(th,t[i]); 
                if isinstance(q,tuple): Rr[i]*=q[0]; H[i]+=q[1]
                else: Rr[i]*=q
        P=np.asarray(c,float)+(Rr*np.cos(th))[...,None]*e+(Rr*np.sin(th))[...,None]*h+H[...,None]*d; L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]); tl=TL.get(m.split('_')[1],4.) if m.startswith('LIVE') else 2.; w=max(1,round(float(pr[:,0].max())*(a1-a0)*.7/tl))*tl; uv=np.stack([np.broadcast_to((th-a0)/(a1-a0)*w,(n,k+1)),np.broadcast_to(L[:,None],(n,k+1))],-1); G_=t[:,None] if g is None else np.asarray(g,float).reshape(-1,1) if np.ndim(g)==1 else g; ax=np.asarray(c,float)+d*float(np.average(pr[:,1],weights=pr[:,0]+1e-6)); s.grid(m,P,uv,G_,f,wrap=abs(a1-a0-2*pi)<1e-6,flip=False)
        q=s.P[-1]; n_=q[3]; R0,t0=s.stack[-1]; ax=R0@ax+t0; o=float(np.sum(n_*(q[1]-ax)*(np.linalg.norm(q[1]-ax,axis=1)**2)[:,None]))
        if (o<0)!=inside: s.P[-1]=(q[0],q[1],q[2][:,::-1],-n_)+q[4:]
        return P if False else s
    def ball(s,m,c,r,k=20,n=12,g=(0,1),f=0.,sq=(1,1,1),d=(0,0,1),lobe=None):
        a=np.linspace(0,pi,n+1); R0=float(np.max(r)) if np.ndim(r) else r; return s.spin(m,[(R0*math.sin(x) if 0<i<n else 0.,-R0*math.cos(x)*sq[2]) for i,x in enumerate(a)],k,np.linspace(g[0],g[1],n+1),f,lobe,c,0,2*pi,d)
    def leaf(s,m,p,d,up,L,W,curl=.4,cup=.15,q=(12,6),shape=None,wav=0.,wn=3.,g=(0,1),f=(0,.6),tw=0.,ph=0.,rib=0.):
        """a petal or a leaf fixed at p, along d, bending to `up`. shape(v): half width 0..1"""
        nr,nc=q; f=(f,f) if np.ndim(f)==0 else f; g=(g,g) if np.ndim(g)==0 else g; d=unit(np.array(d,float)); up=np.array(up,float); up=unit(up-d*np.dot(up,d)+1e-9); sd=np.cross(d,up); v=np.linspace(0,1,nr+1); x=np.linspace(-1,1,nc+1); cu=curl if abs(curl)>1e-3 else 1e-3; C=np.asarray(p,float)+L*((np.sin(v*cu)/cu)[:,None]*d+((1-np.cos(v*cu))/cu)[:,None]*up); nn=unit(up*np.cos(v*cu)[:,None]-d*np.sin(v*cu)[:,None]); w=W*(np.sin(np.clip(v*.95+.03,0,1)*pi)**.62*(1-.18*v) if shape is None else np.array([shape(t) for t in v])); ta=tw*v; S_=sd*np.cos(ta)[:,None]+nn*np.sin(ta)[:,None]; N_=nn*np.cos(ta)[:,None]-sd*np.sin(ta)[:,None]
        P=C[:,None]+S_[:,None]*(w[:,None]*x[None])[...,None]+N_[:,None]*(cup*w[:,None]*(x*x)[None]+wav*w[:,None]*np.sin(v[:,None]*wn*6.283+ph+x[None]*1.2)*np.abs(x[None])+rib*w[:,None]*np.exp(-(x[None]/.10)**2))[...,None]; uv=np.stack([np.broadcast_to(x[None]*W,P.shape[:2]),np.broadcast_to(v[:,None]*L,P.shape[:2])],-1); return s.grid(m,P,uv,lerp(g[0],g[1],v)[:,None]+.18*np.abs(x[None])**2*0,lerp(f[0],f[1],v)[:,None])
    def clay(s,m,fn,lo,hi,h,tris,g=None,f=0.,keep=1,tl=None):
        """a sculpted body, mapped from six sides"""
        from sculpt import components,normals; v,t=march(fn,lo,hi,h); v,t=components(v,t,keep); ob=to_mesh('tg',v,t,tris); C=co(ob.data).copy().astype(float); T_=faces(ob.data).copy(); bpy.data.objects.remove(ob); n=normals(fn,C.astype(np.float32),h*.4).astype(float); a,b,c=C[T_[:,0]],C[T_[:,1]],C[T_[:,2]]; fn_=np.cross(b-a,c-a)
        if (np.einsum('ij,ij->i',fn_,n[T_[:,0]])<0).mean()>.5: T_=T_[:,::-1]; fn_=-fn_
        ax=np.abs(fn_).argmax(1); Q=[];NN=[];U=[];TT=[];GG=[];FF=[]; o=0; gv=np.zeros(len(C)) if g is None else np.asarray(g(C),float); fv=np.broadcast_to(np.asarray(f(C) if callable(f) else f,float),(len(C),))
        for k,(i,j) in enumerate(((1,2),(0,2),(0,1))):
            w=T_[ax==k]; 
            if not len(w): continue
            u,inv=np.unique(w,return_inverse=True); Q.append(C[u]); NN.append(n[u]); U.append(C[u][:,[i,j]]); TT.append(inv.reshape(-1,3)+o); GG.append(gv[u]); FF.append(fv[u]); o+=len(u)
        s.raw(m,np.concatenate(Q),np.concatenate(TT),np.concatenate(NN),np.concatenate(U),np.concatenate(GG),np.concatenate(FF)); return s
    def build(s,*a,**k):
        me=bpy.data.meshes.new(s.name); mats=[]; [mats.append(p[0]) for p in s.P if p[0] not in mats]; v=[];f=[];n=[];uv=[];g=[];fr=[];mi=[]; o=0
        for m,Q,t,N,U,a,b in s.P: v.append(Q); f.append(t+o); n.append(N); uv.append(U); g.append(a); fr.append(b); mi.append(np.full(len(t),mats.index(m))); o+=len(Q)
        v,f,n,uv,g,fr,mi=[np.concatenate(x) for x in(v,f,n,uv,g,fr,mi)]; me.from_pydata(v.tolist(),[],f.tolist()); me.update(); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.polygons.foreach_set('material_index',mi.astype(np.int32)); li=f.ravel(); u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',uv[li].astype(np.float32).ravel())
        x=me.attributes.new('gr','FLOAT','POINT'); x.data.foreach_set('value',np.clip(g,0,1).astype(np.float32)); x=me.attributes.new('fr','FLOAT','POINT'); x.data.foreach_set('value',np.clip(fr,0,1).astype(np.float32)); x=me.attributes.new('fix','INT','FACE'); x.data.foreach_set('value',np.ones(len(f),np.int32)); me.normals_split_custom_set_from_vertices(n.tolist())
        for m in mats: me.materials.append(kit.mat(m))
        ob=bpy.data.objects.new(s.name,me); ob.location=s.origin; ob.rotation_euler=s.rot; ob.parent=s.parent; bpy.context.scene.collection.objects.link(ob); s.obj=ob; ob['cols']=0; return ob
def rbox(x,y,z,c,h,r): # a box with round edges: middle, half sizes, radius
    a=np.abs(x-c[0])-h[0]+r; b=np.abs(y-c[1])-h[1]+r; d=np.abs(z-c[2])-h[2]+r; return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2+np.maximum(d,0)**2)+np.minimum(np.maximum(a,np.maximum(b,d)),0)-r
def G(name,o=(0,0,0),rot=(0,0,0)): return Grown(name,o,rot)
def path(pts,n):
    from beast import path as p_; return p_(pts,n)
_ex=kit.export
def export2(name,*a,**k): # the shade was baked into all three channels: the other two say how far along and how free
    for o in bpy.data.objects:
        if o.type!='MESH' or 'gr' not in o.data.attributes: continue
        me=o.data; ca=me.color_attributes.get('Col')
        if ca is None: ca=me.color_attributes.new('Col','BYTE_COLOR','CORNER'); ca.data.foreach_set('color',np.ones(len(me.loops)*4,np.float32))
        c=np.empty(len(me.loops)*4,np.float32); ca.data.foreach_get('color',c); c=c.reshape(-1,4); li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); av=np.zeros(len(me.vertices)); cn=av.copy(); np.add.at(av,li,c[:,0]); np.add.at(cn,li,1); c[:,0]=(av/np.maximum(cn,1))[li]
        for i,k_ in((1,'gr'),(2,'fr')): x=np.empty(len(me.vertices),np.float32); me.attributes[k_].data.foreach_get('value',x); c[:,i]=x[li]
        c[:,3]=1; ca.data.foreach_set('color',c.ravel()); me.color_attributes.active_color=ca
        for k_ in('gr','fr','fix'): me.attributes.remove(me.attributes[k_])
    _ex(name,*a,**k)
import bigkit; bigkit.export=export2
