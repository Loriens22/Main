"""Shared Blender modelling kit: primitives with bevels, box-projected UVs in metres, AO/lightmap bakes, GLB export."""
import bpy, bmesh, math, os, sys, random, json, time
import numpy as np
from mathutils import Vector as V, Matrix as M, Euler
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..')); TEX=ROOT+'/public/tex'; MOD=ROOT+'/raw'; LM=ROOT+'/public/lm'
pi=math.pi; rad=math.radians
# tile size in metres for box projection
TILE=dict(tread=2.0,satin=2.6,ceram=12,etch=4,podmesh=.12,siding=2,barnwood=2,shingle=2,planks=1.8,wood=1.1,deck=1.8,plaster=2.5,wallpaper=1.2,corrugated=1.4,paint=2.2,rubber=.6,dirt=3,gravel=2,asphalt=5,drygrass=2.5,rock=6,basalt=5,concrete=4,confloor=5,walltile=1.5,rustmetal=2,steel=1.2,darkmetal=1.4,grate=.6,rubberfloor=.6,hull=6,tps=3,quilt=1.0,ribfab=.7,cabin=1.8,foil=1.6,radiator=2,canvas=.9,suitfab=.55,cloth=.28,denim=.24,boot=.35,skin=.16,hair=.22,plaid=.55,solar=1.5,console=2.0,corn=1,bark=1.2,ice=6,sand=5,enamel=6,drowned=5,verdigris=4,oldbone=5,slip=4,wicker=3,rubberold=5,coir=3.2,felt=5,damask=11,newsprint=9,castiron=5,brass=4,leather=4,soap=2.4,tileold=14,agate=5,selen=6,crust=3,slate=5,linen=12,knit=26,terry=16,ticking=34,hemp=3,pegwood=16,copperk=26,sole=24)
MATS={}; _ORI=[False]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); _ORI[0]=False; ALLCOLS.clear() if "ALLCOLS" in globals() else None; random.seed(1)
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; return sc
def mat(name,tint=None,rough=None,metal=None,emit=None,es=1.0,alpha=None,col=None):
    """name = 'texset' or 'texset#hex' (tinted) or 'EMIT_xxx'/'GLASS_xxx'. Material name is the runtime contract."""
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); base=name.split('#')[0].split('@')[0]
    def rgb(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in(0,2,4))+(1,)
    if name.startswith('EMIT_'):
        h=name.split('_')[1]; s=float(name.split('_')[2]) if name.count('_')>1 else 4.; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=rgb(h); b.inputs['Emission Strength'].default_value=s
    elif name.startswith(('CARD','DECAL','HAIR','EYE','FACE')): b.inputs['Base Color'].default_value=(.2,.25,.08,1)
    elif name.startswith('GLASS'): b.inputs['Base Color'].default_value=(.02,.03,.035,1); b.inputs['Roughness'].default_value=.05; b.inputs['Alpha'].default_value=.25
    elif name.startswith('ICE'): b.inputs['Base Color'].default_value=rgb(name.split('_')[1]); b.inputs['Roughness'].default_value=.12; b.inputs['Alpha'].default_value=.22
    elif base.startswith('SCR'): b.inputs['Base Color'].default_value=(.01,.015,.02,1); b.inputs['Roughness'].default_value=.2; b.inputs['Emission Color'].default_value=(.25,.5,.55,1); b.inputs['Emission Strength'].default_value=.35
    elif os.path.exists(f'{TEX}/{base}_a.webp'):
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{TEX}/{base}_a.webp',check_existing=True)
        out=t.outputs['Color']
        if '#' in name:
            mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; nt.links.new(out,mx.inputs[6]); mx.inputs[7].default_value=rgb(name.split('#')[1][:6]); nt.links.new(t.outputs['Alpha'],mx.inputs[0]); out=mx.outputs[2]
        nt.links.new(out,b.inputs['Base Color']); o=nt.nodes.new('ShaderNodeTexImage'); o.image=bpy.data.images.load(f'{TEX}/{base}_o.webp',check_existing=True); o.image.colorspace_settings.name='Non-Color'; sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(o.outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[1],b.inputs['Roughness']); nt.links.new(sp.outputs[2],b.inputs['Metallic'])
        nn=nt.nodes.new('ShaderNodeTexImage'); nn.image=bpy.data.images.load(f'{TEX}/{base}_n.webp',check_existing=True); nn.image.colorspace_settings.name='Non-Color'; nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(nn.outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],b.inputs['Normal'])
        if base=='console':
            e=nt.nodes.new('ShaderNodeTexImage'); e.image=bpy.data.images.load(f'{TEX}/console_e.webp',check_existing=True); nt.links.new(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5
    elif name.startswith('BLD_'): # a house front: panes in a wall, for pictures only
        p=name.split('_'); nn=nt.nodes; uv=nn.new('ShaderNodeUVMap'); sp=nn.new('ShaderNodeSeparateXYZ'); nt.links.new(uv.outputs[0],sp.inputs[0]); w=[]
        for i,(d,lo,hi) in enumerate(((float(p[3]),.12 if p[5]!='b' else -1,.94 if p[5]!='b' else 2),(float(p[4]),.2,.84))):
            q=nn.new('ShaderNodeMath'); q.operation='DIVIDE'; nt.links.new(sp.outputs[i],q.inputs[0]); q.inputs[1].default_value=d; f=nn.new('ShaderNodeMath'); f.operation='FRACT'; nt.links.new(q.outputs[0],f.inputs[0])
            for op,v in(('GREATER_THAN',lo),('LESS_THAN',hi)): g=nn.new('ShaderNodeMath'); g.operation=op; nt.links.new(f.outputs[0],g.inputs[0]); g.inputs[1].default_value=v; w.append(g)
        k=w[0]
        for g in w[1:]: mu=nn.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(k.outputs[0],mu.inputs[0]); nt.links.new(g.outputs[0],mu.inputs[1]); k=mu
        mx=nn.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(k.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=rgb(p[1]); mx.inputs[7].default_value=tuple(c*.25 for c in rgb(p[2])[:3])+(1,); nt.links.new(mx.outputs[2],b.inputs['Base Color']); ro=nn.new('ShaderNodeMix'); nt.links.new(k.outputs[0],ro.inputs[0]); ro.inputs[2].default_value=.6; ro.inputs[3].default_value=.06; nt.links.new(ro.outputs[0],b.inputs['Roughness'])
    else: # plain colour: 'PLAIN_hex_rough_metal'
        p=name.split('_'); b.inputs['Base Color'].default_value=rgb(p[1]); b.inputs['Roughness'].default_value=float(p[2]) if len(p)>2 else .5; b.inputs['Metallic'].default_value=min(.9,float(p[3])) if len(p)>3 else 0 # never a full metal: it has no diffuse part, and the light bake would come out black
    MATS[name]=m; return m
_BOX={}
def boxshape(d,bev,seg,taper):
    """corners and faces of a (bevelled) box, worked out once per size in a mesh of its own: Blender's operators walk over the whole mesh each time"""
    k=(round(d[0],5),round(d[1],5),round(d[2],5),round(bev,5),seg,taper)
    if k in _BOX: return _BOX[k]
    t=bmesh.new(); vs=bmesh.ops.create_cube(t,size=1)['verts']
    for v in vs:
        v.co=V((v.co.x*d[0],v.co.y*d[1],v.co.z*d[2]))
        if taper and v.co.z>0: v.co.x*=taper[0]; v.co.y*=taper[1]
    if bev>0: bmesh.ops.bevel(t,geom=t.edges[:],offset=min(bev,min(d)*.45),segments=seg,profile=.5,affect='EDGES')
    bmesh.ops.recalc_face_normals(t,faces=t.faces[:]); t.verts.index_update(); r=_BOX[k]=([v.co.copy() for v in t.verts],[[v.index for v in f.verts] for f in t.faces]); t.free(); return r
class Part:
    """accumulates geometry in one bmesh; becomes a single object (one draw call per material)"""
    def __init__(s,name,parent=None,origin=(0,0,0),rot=(0,0,0)):
        s.name=name; s.bm=bmesh.new(); s.uv=s.bm.loops.layers.uv.new('UVMap'); s.bm.faces.layers.int.new('fix'); s.bm.faces.layers.int.new('bv'); s.mats=[]; s.parent=parent; s.origin=V(origin); s.rot=rot; s.stack=[M.Identity(4)]; s.cols=[]
    # ---- transforms
    def at(s,x=0,y=0,z=0,rx=0,ry=0,rz=0,sc=1): 
        class C:
            def __enter__(c): s.stack.append(s.stack[-1]@M.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4()@M.Scale(sc,4))
            def __exit__(c,*a): s.stack.pop()
        return C()
    def look(s,to):
        """everything made inside this block shows its front to `to` (a point, or a function centre -> point) and is left alone by orient_all"""
        class C:
            def __enter__(c): c.n=len(s.bm.faces); c.T=s.stack[-1].copy()
            def __exit__(c,*a):
                s.bm.faces.ensure_lookup_table(); L=s.bm.faces.layers.int.get('fix') or s.bm.faces.layers.int.new('fix'); s.bm.faces.ensure_lookup_table(); s.bm.normal_update(); I=c.T.inverted(); bad=[]
                for f in s.bm.faces[c.n:]:
                    f[L]=1; o=f.calc_center_median(); t=c.T@V(to(I@o) if callable(to) else to)
                    if f.normal.dot(t-o)<0: bad.append(f)
                for f in bad: f.normal_flip()
        return C()
    def mi(s,m):
        if m not in s.mats: s.mats.append(m); mat(m)
        return s.mats.index(m)
    def _finish(s,faces,m,uv='box',smooth=False,tile=None,uvrect=None,uo=None):
        k=s.mi(m); T=s.stack[-1]; base=m.split('#')[0].split('@')[0]; t=tile or TILE.get(base,1.0); o=uo if uo is not None else (random.random()*7,random.random()*7)
        vs=set()
        for f in faces:
            f.material_index=k; f.smooth=smooth
            n=f.normal
            for l in f.loops:
                c=l.vert.co; vs.add(l.vert)
                if uv=='box':
                    ax=max(range(3),key=lambda i:abs(n[i])); u=(c.y,c.x,c.x)[ax]; v=(c.z,c.z,c.y)[ax]; 
                    if (ax==0 and n.x<0) or (ax==1 and n.y>0) or (ax==2 and n.z<0): u=-u
                    l[s.uv].uv=(u/t+o[0],v/t+o[1])
        for v in vs: v.co=T@v.co
    # ---- primitives
    def box(s,c,d,m,bev=.0,seg=1,rot=None,smooth=False,uvr=None,face=None,col=False,tile=None,taper=None,w=False):
        """c centre, d size, bev bevel radius. uvr=(u0,v0,u1,v1) maps atlas onto side `face`"""
        X=M.Translation(c)@(Euler(rot).to_matrix().to_4x4() if rot else M.Identity(4)); W,Q=boxshape(d,bev,seg,taper); bv=[s.bm.verts.new(v) for v in W]; vv=set(bv); fs=[s.bm.faces.new([bv[i] for i in q]) for q in Q]
        s._uvlocal(fs,m,tile,V(c) if w else None)
        if uvr:
            nd={'+x':(1,0,0),'-x':(-1,0,0),'+y':(0,1,0),'-y':(0,-1,0),'+z':(0,0,1),'-z':(0,0,-1)}[face or '-y']
            for f in fs:
                if f.normal.dot(V(nd))>.9:
                    for l in f.loops:
                        p=l.vert.co; ax=[i for i in range(3) if abs(nd[i])<.5]; a=p[ax[0]]/d[ax[0]]+.5; b=p[ax[1]]/d[ax[1]]+.5
                        if nd in((-1,0,0),(0,1,0),(0,0,-1)): a=1-a
                        l[s.uv].uv=(uvr[0]+(uvr[2]-uvr[0])*a,uvr[1]+(uvr[3]-uvr[1])*b)
        T=s.stack[-1]@X; k=s.mi(m)
        for v in vv: v.co=T@v.co
        for f in fs: f.material_index=k; f.smooth=smooth or bev>0
        if bev>0 and seg==1:
            B=s.bm.faces.layers.int['bv']
            for f in fs: f[B]=1
        if col: s.cols.append((T.copy(),tuple(d)))
        return fs
    def _uvlocal(s,fs,m,tile=None,wc=None):
        base=m.split('#')[0].split('@')[0]; t=tile or TILE.get(base,1.0); o=(random.random()*7,random.random()*7) if wc is None else (0,0); wc=wc or V((0,0,0))
        for f in fs:
            f.normal_update(); n=f.normal; ax=max(range(3),key=lambda i:abs(n[i]))
            for l in f.loops:
                c=l.vert.co+wc; u=(c.y,c.x,c.x)[ax]; v=(c.z,c.z,c.y)[ax]
                if (ax==0 and n.x<0) or (ax==1 and n.y>0) or (ax==2 and n.z<0): u=-u
                l[s.uv].uv=(u/t+o[0],v/t+o[1])
    def lathe(s,prof,m,n=24,axis='z',c=(0,0,0),rot=None,smooth=True,cap=True,a0=0,a1=2*pi,tile=None,sharp=35):
        """profile [(radius,height)...] revolved. axis z/x/y"""
        if m.startswith('EMIT_') and 4<=len(prof)<=9: # a flame and a bulb have no corners
            q=[V((r,h)) for r,h in prof]; d=[(q[i+1]-q[i]) for i in range(len(q)-1)]
            if all(e.length>1e-7 for e in d) and all(d[i].angle(d[i+1])<1.35 for i in range(len(d)-1)):
                P=[]; k_=5
                for i in range(len(q)-1):
                    a_,b_,c_,e_=q[max(i-1,0)],q[i],q[i+1],q[min(i+2,len(q)-1)]; P+=[.5*((2*b_)+(c_-a_)*u+(2*a_-5*b_+4*c_-e_)*u*u+(3*b_-a_-3*c_+e_)*u**3) for u in(j/k_ for j in range(k_))]
                prof=[(max(0.,x[0]),x[1]) for x in P+[q[-1]]]; prof=[x for i,x in enumerate(prof) if x[0]>1e-6 or i in(0,len(prof)-1)]; n=max(n,16)
        base=m.split('#')[0].split('@')[0]; t=tile or TILE.get(base,1.0); full=abs(a1-a0-2*pi)<1e-6; N=n if full else n+1; R=[]; o=random.random()*5
        Q={'z':M.Identity(4),'x':Euler((0,pi/2,0)).to_matrix().to_4x4(),'y':Euler((-pi/2,0,0)).to_matrix().to_4x4()}[axis]; T=s.stack[-1]@M.Translation(c)@(Euler(rot).to_matrix().to_4x4() if rot else M.Identity(4))@Q; k=s.mi(m)
        for r,h in prof:
            if r<1e-6: R.append([s.bm.verts.new(T@V((0,0,h)))]); continue
            R.append([s.bm.verts.new(T@V((r*math.cos(a0+(a1-a0)*i/n),r*math.sin(a0+(a1-a0)*i/n),h))) for i in range(N)])
        fs=[]; L=0
        for j in range(len(R)-1):
            A,B=R[j],R[j+1]; dl=math.hypot(prof[j+1][0]-prof[j][0],prof[j+1][1]-prof[j][1]); rm=max(prof[j][0],prof[j+1][0]); ucount=max(1,round(rm*(a1-a0)/t))
            for i in range(n):
                i2=(i+1)%len(A) if len(A)>1 else 0; j2=(i+1)%len(B) if len(B)>1 else 0
                if len(A)==1 and len(B)==1: continue
                if len(A)==1: q=[(A[0],i+.5,0),(B[j2],i+1,1),(B[i],i,1)]
                elif len(B)==1: q=[(A[i],i,0),(A[i2],i+1,0),(B[0],i+.5,1)]
                else: q=[(A[i],i,0),(A[i2],i+1,0),(B[j2],i+1,1),(B[i],i,1)]
                try: f=s.bm.faces.new([x[0] for x in q])
                except ValueError: continue
                for l,x in zip(f.loops,q): l[s.uv].uv=(x[1]/n*ucount+o,(L+dl*x[2])/t)
                f.material_index=k; f.smooth=smooth; fs.append(f)
            L+=dl
        if cap and full:
            for ring,fl in((R[0],True),(R[-1],False)):
                if len(ring)>2:
                    f=s.bm.faces.new(ring[::-1] if fl else ring); f.material_index=k; fs.append(f)
                    for l,i in zip(f.loops,range(len(ring))): a=2*pi*i/len(ring); r=prof[0 if fl else -1][0]; l[s.uv].uv=(math.cos(a)*r/t+o,math.sin(a)*r/t)
        # sharp edges between steep profile changes handled by auto smooth angle at build
        return fs
    def cyl(s,c,r,h,m,n=20,axis='z',bev=0,r2=None,rot=None,col=False,cap=True,tile=None):
        r2=r if r2 is None else r2; b=bev; p=[(r-b,-h/2),(r,-h/2+b),(r2,h/2-b),(r2-b,h/2)] if b else [(r,-h/2),(r2,h/2)]
        f=s.lathe(p,m,n,axis,c,rot,cap=cap,tile=tile)
        if col: s.cols.append((s.stack[-1]@M.Translation(c)@(Euler(rot).to_matrix().to_4x4() if rot else M.Identity(4)),{'z':(2*r*.9,2*r*.9,h),'x':(h,2*r*.9,2*r*.9),'y':(2*r*.9,h,2*r*.9)}[axis]))
        return f
    def torus(s,c,R,r,m,n=32,k=10,axis='z',a0=0,a1=2*pi,rot=None):
        T=[]; full=abs(a1-a0-2*pi)<1e-6
        return s._sweep([(V((R*math.cos(a0+(a1-a0)*i/n),R*math.sin(a0+(a1-a0)*i/n),0)),r) for i in range(n+(0 if full else 1))],m,k,full,M.Translation(c)@(Euler(rot).to_matrix().to_4x4() if rot else M.Identity(4))@{'z':M.Identity(4),'x':Euler((0,pi/2,0)).to_matrix().to_4x4(),'y':Euler((pi/2,0,0)).to_matrix().to_4x4()}[axis])
    def tube(s,pts,r,m,k=8,closed=False,smoothn=0,cap=True):
        """pipe along points, optional catmull subdivision"""
        P=[V(p) for p in pts]
        if smoothn:
            Q=[]; n=len(P)
            for i in range(n-1):
                a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]
                for j in range(smoothn):
                    t=j/smoothn; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
            P=Q+[P[-1]]
        return s._sweep([(p,r) for p in P],m,k,closed,M.Identity(4),cap)
    def _sweep(s,pr,m,k,closed,X,cap=True):
        T=s.stack[-1]@X; base=m.split('#')[0].split('@')[0]; t=TILE.get(base,1.0); mi=s.mi(m); n=len(pr); P=[p for p,_ in pr]; R=[]; up=None; L=0; o=random.random()*5; Ls=[]
        for i in range(n):
            a=P[(i-1)%n] if closed or i>0 else P[i]; b=P[(i+1)%n] if closed or i<n-1 else P[i]; d=(b-a).normalized()
            if up is None: up=d.orthogonal().normalized()
            up=(up-d*up.dot(d)).normalized(); sd=d.cross(up); r=pr[i][1]
            R.append([s.bm.verts.new(T@(P[i]+(up*math.cos(2*pi*j/k)+sd*math.sin(2*pi*j/k))*r)) for j in range(k)]); Ls.append(L); L+=(P[(i+1)%n]-P[i]).length
        fs=[]; uc=max(1,round(2*pi*pr[0][1]/t*2)/2)
        for i in range(n if closed else n-1):
            A,B=R[i],R[(i+1)%n]; l0=Ls[i]; l1=l0+(P[(i+1)%n]-P[i]).length
            for j in range(k):
                j2=(j+1)%k; f=s.bm.faces.new([A[j],A[j2],B[j2],B[j]]); f.material_index=mi; f.smooth=True
                for l,uv in zip(f.loops,[(j,l0),(j+1,l0),(j+1,l1),(j,l1)]): l[s.uv].uv=(uv[0]/k*uc+o,uv[1]/t)
                fs.append(f)
        if cap and not closed:
            for ring in(R[0][::-1],R[-1]):
                f=s.bm.faces.new(ring); f.material_index=mi; fs.append(f)
        return fs
    def poly(s,pts,m,thick=0,axis='z',bev=0,uvr=None,tile=None,smooth=False):
        """flat ngon extruded by thick (pts 2D in plane perpendicular to axis, or 3D when thick is vector)"""
        T=s.stack[-1]; k=s.mi(m)
        f3=(lambda p,h:V((p[0],p[1],h))) if axis=='z' else (lambda p,h:V((h,p[0],p[1]))) if axis=='x' else (lambda p,h:V((p[0],h,p[1])))
        tmp=bmesh.new(); a=[tmp.verts.new(f3(p,0)) for p in pts]; tmp.faces.new(a)
        if thick:
            r=bmesh.ops.extrude_face_region(tmp,geom=tmp.faces[:]); bmesh.ops.translate(tmp,verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)],vec=f3((0,0),thick))
        bmesh.ops.recalc_face_normals(tmp,faces=tmp.faces[:])
        if bev: bmesh.ops.bevel(tmp,geom=tmp.edges[:],offset=bev,segments=1,affect='EDGES',profile=.5)
        fs=s._merge(tmp,m,tile,smooth or bev>0)
        if bev:
            B=s.bm.faces.layers.int['bv']
            for f in fs: f[B]=1
        return fs
    def _merge(s,tmp,m,tile=None,smooth=False,uvbox=True):
        k=s.mi(m); T=s.stack[-1]; mp={v:s.bm.verts.new(v.co) for v in tmp.verts}; fs=[]
        for f in tmp.faces:
            try: g=s.bm.faces.new([mp[v] for v in f.verts])
            except ValueError: continue
            g.material_index=k; g.smooth=smooth; fs.append(g)
        for g in fs: g.normal_update()
        s._uvlocal(fs,m,tile)
        for v in mp.values(): v.co=T@v.co
        tmp.free(); return fs
    def grid(s,fn,nu,nv,m,smooth=True,tile=None,closed_u=False,flip=False,mfn=None,uvfn=None,cut=False):
        """parametric surface fn(u,v)->(x,y,z), metric UVs; mfn(u,v)->material name. cut: a colour ends on its own line and not on that of the nearest square"""
        T=s.stack[-1]; Vv=[[V(fn(i/nu,j/nv)) for i in range(nu+1)] for j in range(nv+1)]; B=[[s.bm.verts.new(T@Vv[j][i]) for i in range(nu+(0 if closed_u else 1))] for j in range(nv+1)]; fs=[]
        # metric param lengths
        U=[0]; 
        for i in range(nu): U.append(U[-1]+max((Vv[j][i+1]-Vv[j][i]).length for j in range(0,nv+1,max(1,nv//4))))
        W=[0]
        for j in range(nv): W.append(W[-1]+max((Vv[j+1][i]-Vv[j][i]).length for i in range(0,nu+1,max(1,nu//4))))
        for j in range(nv):
            for i in range(nu):
                i2=(i+1)%nu if closed_u else i+1; q=[(j,i,i),(j,i2,i+1),(j+1,i2,i+1),(j+1,i,i)]
                if flip: q=q[::-1]
                if cut and mfn:
                    Lq=[mfn(c/nu,a/nv) for a,_,c in q]
                    if len(set(Lq))>1:
                        if not hasattr(s,'_cuts'): s._cuts={}
                        def cross(A_,B_):
                            k=frozenset((A_[0],B_[0])); e=s._cuts.get(k)
                            if e is None:
                                lo,hi=0.,1.
                                for _ in range(9):
                                    x=(lo+hi)/2
                                    if mfn((A_[1]+(B_[1]-A_[1])*x)/nu,(A_[2]+(B_[2]-A_[2])*x)/nv)==A_[3]: lo=x
                                    else: hi=x
                                x=min(.95,max(.05,(lo+hi)/2)); e=s._cuts[k]=(s.bm.verts.new(A_[0].co+(B_[0].co-A_[0].co)*x),x,A_[0])
                            x=e[1] if e[2] is A_[0] else 1-e[1]; return(e[0],A_[1]+(B_[1]-A_[1])*x,A_[2]+(B_[2]-A_[2])*x,None)
                        Q=[(B[a][b],c,a,l) for (a,b,c),l in zip(q,Lq)]; out=[]
                        for tr in((Q[0],Q[1],Q[2]),(Q[0],Q[2],Q[3])):
                            i_,j_,k_=tr; n_=len({x[3] for x in tr})
                            if n_==1: out.append((tr,i_[3])); continue
                            if n_==3:
                                x_,y_,z_=cross(i_,j_),cross(j_,k_),cross(k_,i_); o=(s.bm.verts.new((x_[0].co+y_[0].co+z_[0].co)/3),(x_[1]+y_[1]+z_[1])/3,(x_[2]+y_[2]+z_[2])/3,None)
                                out+=[((i_,x_,o),i_[3]),((i_,o,z_),i_[3]),((j_,y_,o),j_[3]),((j_,o,x_),j_[3]),((k_,z_,o),k_[3]),((k_,o,y_),k_[3])]; continue
                            while i_[3]!=j_[3]: i_,j_,k_=j_,k_,i_
                            x_,y_=cross(j_,k_),cross(k_,i_); out+=[((k_,y_,x_),k_[3]),((i_,j_,x_),i_[3]),((i_,x_,y_),i_[3])]
                        for tr,mm in out:
                            if mm is None or len({tuple(round(c,6) for c in x[0].co) for x in tr})<3: continue
                            f=s.bm.faces.new([x[0] for x in tr]); f.material_index=s.mi(mm); f.smooth=smooth; t=tile or TILE.get(mm.split('#')[0],1.0)
                            for l,(_,c,a,_l) in zip(f.loops,tr):
                                ci,ai=min(int(c),nu-1),min(int(a),nv-1); l[s.uv].uv=uvfn(c/nu,a/nv) if uvfn else ((U[ci]+(U[ci+1]-U[ci])*(c-ci))/t,(W[ai]+(W[ai+1]-W[ai])*(a-ai))/t)
                            fs.append(f)
                        continue
                mm=mfn((i+.5)/nu,(j+.5)/nv) if mfn else m
                if mm is None: continue
                vv=[B[a][b] for a,b,_ in q]
                if len(set(vv))<4 or len({tuple(round(c,5) for c in v.co) for v in vv})<3: continue
                f=s.bm.faces.new(vv); f.material_index=s.mi(mm); f.smooth=smooth; t=tile or TILE.get(mm.split('#')[0],1.0)
                for l,(a,b,c) in zip(f.loops,q): l[s.uv].uv=uvfn(c/nu,a/nv) if uvfn else (U[c]/t,W[a]/t)
                fs.append(f)
        return fs
    def inst(s,other,mtx=None):
        """copy another Part's geometry in"""
        T=s.stack[-1]@(mtx or M.Identity(4)); mp={v:s.bm.verts.new(T@v.co) for v in other.bm.verts}; flip=T.determinant()<0
        for f in other.bm.faces:
            vs=[mp[v] for v in f.verts]; ls=list(f.loops)
            if flip: vs=vs[::-1]; ls=ls[::-1]
            try: g=s.bm.faces.new(vs)
            except ValueError: continue
            g.material_index=s.mi(other.mats[f.material_index]); g.smooth=f.smooth
            for a,b in zip(g.loops,ls): a[s.uv].uv=b[other.uv].uv
        for t,d in other.cols: s.cols.append((T@t,d))
    def mirror_x(s):
        """duplicate all geometry mirrored over local X"""
        o=Part('tmp'); o.mats=list(s.mats); o.bm.free(); o.bm=s.bm.copy(); o.uv=o.bm.loops.layers.uv.active; o.cols=list(s.cols); s.inst(o,M.Scale(-1,4,(1,0,0))); o.bm.free()
    def colbox(s,c,d,rot=None): s.cols.append((s.stack[-1]@M.Translation(c)@(Euler(rot).to_matrix().to_4x4() if rot else M.Identity(4)),tuple(d)))
    # ---- build
    def build(s,smooth_angle=38,weld=False):
        if weld: bmesh.ops.remove_doubles(s.bm,verts=s.bm.verts[:],dist=.0004)
        me=bpy.data.meshes.new(s.name); s.bm.to_mesh(me); s.bm.free(); o=bpy.data.objects.new(s.name,me); bpy.context.scene.collection.objects.link(o)
        for m in s.mats: me.materials.append(mat(m))
        o.location=s.origin; o.rotation_euler=s.rot
        if s.parent: o.parent=s.parent
        try: me.set_sharp_from_angle(angle=rad(smooth_angle))
        except Exception as e: print('sharp',e)
        o['cols']=0; s.obj=o; ALLCOLS.extend((o,t,d) for t,d in s.cols); return o
ALLCOLS=[]
def empty(name,loc,rot=(0,0,0),parent=None,**k):
    o=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if parent: o.parent=parent
    for a,b in k.items(): o[a]=b
    return o
MOVES=set()
def carve(o,boxes,eps=1e-4):
    """cut a built object out of axis-aligned boxes (x0,x1,y0,y1,z0,z1) in its own coordinates: a hull must never reach into the rooms it covers"""
    bm=bmesh.new(); bm.from_mesh(o.data); n0=len(bm.faces); gone=0
    for x0,x1,y0,y1,z0,z1 in boxes:
        lo,hi=V((x0,y0,z0)),V((x1,y1,z1))
        def near():
            L=[]
            for f in bm.faces:
                c=[v.co for v in f.verts]
                if all(min(p[i] for p in c)<hi[i]-eps and max(p[i] for p in c)>lo[i]+eps for i in range(3)): L.append(f)
            return L
        for i in range(3):
            for co in(lo,hi):
                F=near()
                if not F: break
                no=V((0,0,0)); no[i]=1; bmesh.ops.bisect_plane(bm,geom=list({e for f in F for e in(*f.verts,*f.edges)})+F,dist=eps,plane_co=co,plane_no=no)
        D=[f for f in near() if all(lo[i]-eps<f.calc_center_median()[i]<hi[i]+eps for i in range(3))]; gone+=len(D); bmesh.ops.delete(bm,geom=D,context='FACES')
    bm.to_mesh(o.data); bm.free(); o.data.update(); print('carved',o.name,n0,'->',len(o.data.polygons),'faces,',gone,'removed')
def build_cols(name='COL'):
    """merge collision proxies into one mesh in world space of the root"""
    bpy.context.view_layer.update(); bm=bmesh.new()
    for o,t,d in ALLCOLS:
        if o.name in MOVES: continue # a part that travels brings its own shape along (tools/solid.mjs)
        r=bmesh.ops.create_cube(bm,size=1,matrix=o.matrix_world@t@M.Diagonal((d[0],d[1],d[2],1)))
    if not bm.verts: return None
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); ALLCOLS.clear(); o.hide_render=True; return o
_ORI=[False]
def weigh(objs):
    """bevelled edges share their corners: every corner takes the direction of the largest face it belongs to, so flat faces stay flat and only the bevel is round"""
    for me in {o.data.name:o.data for o in objs if o.type=='MESH'}.values():
        at=me.attributes.get('bv'); nf=len(me.polygons)
        if not at or not nf: continue
        bv=np.zeros(nf,np.int32); at.data.foreach_get('value',bv); bv=bv>0
        if not bv.any(): continue
        nl=len(me.loops); lv=np.empty(nl,np.int64); me.loops.foreach_get('vertex_index',lv); lt=np.empty(nf,np.int64); me.polygons.foreach_get('loop_total',lt); lf=np.repeat(np.arange(nf),lt); ar=np.empty(nf); me.polygons.foreach_get('area',ar); fn=np.empty(nf*3); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3)
        cn=np.empty(nl*3,np.float32); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3); L=np.where(bv[lf])[0]; L=L[np.argsort(ar[lf[L]],kind='stable')]; best=np.zeros(len(me.vertices),np.int64); best[lv[L]]=lf[L]; cn[L]=fn[best[lv[L]]]
        le=np.empty(nl,np.int64); me.loops.foreach_get('edge_index',le); sh=me.attributes.get('sharp_edge') or me.attributes.new('sharp_edge','BOOLEAN','EDGE'); e=np.zeros(len(me.edges),bool); sh.data.foreach_get('value',e); e[le[bv[lf]]]=False; sh.data.foreach_set('value',e); me.normals_split_custom_set(cn.tolist())
def orient_all(skip=()):
    """The game culls back faces, Cycles does not: make every primitive face the open side. Closed islands by signed volume, open sheets by looking out from both sides, at the island's own scale: a pole of four hundred metres is judged like a pencil."""
    if _ORI[0]: return
    _ORI[0]=True; from mathutils.bvhtree import BVHTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    t=time.time(); bpy.context.view_layer.update(); ob=[o for o in bpy.data.objects if o.type=='MESH' and len(o.data.polygons) and not o.name.startswith('COL')]; VV=[]; TT=[]; k=0; keepT={}
    for o in ob:
        me=o.data; me.calc_loop_triangles(); W=np.array(o.matrix_world); a=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',a); a=a.reshape(-1,3)@W[:3,:3].T+W[:3,3]; T=np.empty(len(me.loop_triangles)*3,np.int64); me.loop_triangles.foreach_get('vertices',T); T=T.reshape(-1,3); pi_=np.empty(len(T),np.int64); me.loop_triangles.foreach_get('polygon_index',pi_); keepT[o.name]=(a,T,pi_)
        if 'GLASS' in o.name: continue
        thin=np.array([bool(m) and m.name.startswith(('DECAL','GLASS','CARD')) for m in me.materials] or [False]); mq=np.empty(len(me.polygons),np.int64); me.polygons.foreach_get('material_index',mq); VV.append(a); TT.append(T[~thin[np.minimum(mq[pi_],len(thin)-1)]]+k); k+=len(a)
    bv=BVHTree.FromPolygons(np.concatenate(VV).tolist(),np.concatenate(TT).tolist(),all_triangles=True); rn=random.Random(5); rep={}; dirs=[]
    for i in range(12): z=math.sqrt((i+.5)/12); a=i*2.39996; r=math.sqrt(1-z*z); dirs.append((r*math.cos(a),r*math.sin(a),z))
    done=set()
    for o in ob:
        if o.name in skip or o.data.name in done: continue
        done.add(o.data.name)
        me=o.data; nf=len(me.polygons); inner=o.name[:2] in('R_','F_') or o.name[:2]=='G_'; P,T,pi_=keepT[o.name]; turned=np.linalg.det(np.array(o.matrix_world)[:3,:3])<0
        nv=len(P); e=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); _,lab=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(nv,nv)),directed=False); nl=lab.max()+1; tl=lab[T[:,0]]
        lo=np.full((nl,3),1e18); hi=np.full((nl,3),-1e18); np.minimum.at(lo,lab,P); np.maximum.at(hi,lab,P); size=np.maximum((hi-lo).max(1),1e-9)
        # an island whose edges meet again at the same places is closed, whatever its seams say
        key=np.concatenate([lab[:,None],np.round((P-lo[lab])/size[lab][:,None]*1e5).astype(np.int64)],1); _,w=np.unique(key,axis=0,return_inverse=True); w=w.reshape(-1); wt=w[T]; ok=(wt[:,0]!=wt[:,1])&(wt[:,1]!=wt[:,2])&(wt[:,0]!=wt[:,2]); we=np.sort(np.concatenate([wt[ok][:,[0,1]],wt[ok][:,[1,2]],wt[ok][:,[2,0]]]),1); wl=np.concatenate([tl[ok]]*3); _,inv,ct=np.unique(we[:,0]*(w.max()+1)+we[:,1],return_inverse=True,return_counts=True); ctt=ct[inv.reshape(-1)]; opn=np.zeros(nl,bool); opn[wl[ctt!=2]]=True; vp=np.zeros((w.max()+1,3)); vp[w]=P; rim=np.bincount(wl[ctt==1],np.linalg.norm(vp[we[ctt==1][:,0]]-vp[we[ctt==1][:,1]],axis=1),minlength=nl)
        a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]]; cr=np.cross(b-a,c-a)*(-1 if turned else 1); ar=np.linalg.norm(cr,axis=1)/2; ce=(a+b+c)/3; A=np.bincount(tl,ar,minlength=nl); cen=np.stack([np.bincount(tl,ce[:,i]*ar,minlength=nl)/np.maximum(A,1e-15) for i in range(3)],1); vol=np.bincount(tl,((ce-cen[tl])*cr).sum(1)/6,minlength=nl)
        fx=np.zeros(nf,np.int32); at=me.attributes.get('fix'); at and at.data.foreach_get('value',fx); keep=np.bincount(tl,fx[pi_],minlength=nl)>0; flip=np.zeros(nl,bool); od=np.argsort(tl,kind='stable'); st=np.searchsorted(tl[od],np.arange(nl+1)); mi=np.empty(nf,np.int64); me.polygons.foreach_get('material_index',mi); tw={}; nq=np.bincount(tl,minlength=nl); nvl=np.bincount(lab,minlength=nl); vo=np.argsort(lab,kind='stable'); vs=np.searchsorted(lab[vo],np.arange(nl+1)); [tw.setdefault((int(nq[i]),int(nvl[i])),[]).append(i) for i in range(nl) if opn[i] and nq[i]]
        for g in tw.values(): # two sheets on the very same points: back to back, as drawn
            if len(g)<2: continue
            pr={}
            for i in g: pr.setdefault(tuple(int(round(float(x)*20)) for x in (lo[i]+hi[i])/size[i]),[]).append(i)
            for h in pr.values():
                for x in range(len(h)):
                    for y in range(x+1,len(h)):
                        a_,b_=P[vo[vs[h[x]]:vs[h[x]+1]]],P[vo[vs[h[y]]:vs[h[y]+1]]]; q=lambda w_:w_[np.lexsort(np.round((w_-lo[h[x]])/size[h[x]]*1e4).T)]
                        if np.abs(q(a_)-q(b_)).max()<3e-4*size[h[x]]: keep[h[x]]=keep[h[y]]=True
        for i in range(nl):
            if st[i]==st[i+1] or keep[i]: continue
            if not opn[i]:
                flip[i]=vol[i]<-1e-6*size[i]**3*.01
                if os.environ.get('ORI_D') and o.name in os.environ['ORI_D'].split(','): print('  LM closed',o.name,round(vol[i]/size[i]/A[i],4),'flip' if flip[i] else '',round(size[i],2),flush=True)
                continue
            g=od[st[i]:st[i+1]]; g=g[ar[g]>0]
            if not len(g): continue
            n=min(len(g),14 if len(g)>8 else 6); pick=g if len(g)<=n else rn.choices(list(g),weights=list(ar[g]),k=n); L=size[i]*.6 if not inner else max(size[i]*.6,8.); eps=max(2e-5,L*2e-4); sc=[0.,0.]; win=[0,0]; ds=[]; out=[0,0]
            for f in pick:
                p=V(ce[f]); nn=V(cr[f]/(2*ar[f])); q=nn.to_track_quat('Z','Y').to_matrix(); s0=tuple(sc)
                for s,sg in((0,1),(1,-1)):
                    for d in dirs: v=q@V(d)*sg; h=bv.ray_cast(p+nn*sg*eps+v*eps,v,L*4)[3]; sc[s]+=min(h,L)/L if h is not None else (0. if inner else 1.5); out[s]+=h is None
                d0,d1=sc[0]-s0[0],sc[1]-s0[1]; win[0]+=d0>d1*1.25+.02; win[1]+=d1>d0*1.25+.02; ds.append((d0,d1))
            m0,m1=[sorted(x[k] for x in ds)[len(ds)//2]+.03 for k in(0,1)]; a0,a1=[x/len(pick)/12+.1 for x in sc]; flip[i]=sc[1]>sc[0]*1.25+.02*len(pick)
            if not inner and .8<(sc[1]+.1)/(sc[0]+.1)<1.45 and max(out)>=max(6,.05*len(pick)*12) and max(out)>2.5*min(out) and win[out[1]<=out[0]]<=2*win[out[1]>out[0]]+1: # as roomy behind as in front: then the front is where somebody outside could look in from
                w_=out[1]>out[0]
                if w_!=flip[i]: print('  LM out',o.name,me.materials[mi[pi_[g[0]]]].name if len(me.materials) else '-',len(g),'size',round(size[i],2),'room',round(sc[0]/len(pick)/12,2),round(sc[1]/len(pick)/12,2),'out',*out,'now','flip' if w_ else 'stay',flush=True)
                flip[i]=w_
            if rim[i]**2/12.6<.2*A[i] and abs(vol[i])>1e-3*size[i]*A[i]: # all but closed. A lining looks inwards nearly everywhere, a tube in the open outwards; what is buried on both sides goes by its volume
                flip[i]=m1>m0 if max(m0,m1)>3*min(m0,m1) else a1>a0 if max(a0,a1)>1.6*min(a0,a1) else vol[i]<0
            if os.environ.get('ORI_D') and o.name in os.environ['ORI_D'].split(','): print('  LM vote',o.name,'vol',round(vol[i]/size[i]/A[i],4),'rim',round(rim[i]**2/12.6/A[i],3),'win',*win,me.materials[mi[pi_[g[0]]]].name,len(g),round(sc[0]/len(pick)/12,2),round(sc[1]/len(pick)/12,2),'flip' if flip[i] else '','size',round(size[i],2),flush=True)
        fl=np.zeros(nf,np.int64); fl[pi_]=tl; bad=np.nonzero(flip[fl])[0]
        if len(bad):
            fa=np.bincount(pi_,ar,minlength=nf)
            for f in bad: q=(o.name,me.materials[mi[f]].name if len(me.materials) else '-'); rep[q]=rep.get(q,0)+fa[f]
            bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.reverse_faces(bm,faces=[bm.faces[int(f)] for f in bad]); bm.to_mesh(me); bm.free(); me.update()
    R=sorted(rep.items(),key=lambda e:-e[1]); print('  LM ORIENT',len(R),'groups',round(sum(rep.values()),1),'m2',round(time.time()-t,1),'s',flush=True)
    for q,a in R[:int(os.environ.get('ORI_N',12))]: print('  LM   flip',*q,round(a,2),flush=True)
    if arg('ori'): os._exit(0)
def broad(o,dist,rays=28):
    """The shade in a corner reaches a step or two, not over a slab ten metres wide: large faces take their light from what their middle sees"""
    from mathutils.bvhtree import BVHTree
    me=o.data; reach=max(.5,.12*dist); T=None; C=me.color_attributes[0].data; n=len(C); c=np.empty(n*4,np.float32); C.foreach_get('color',c); c=c.reshape(-1,4); R=random.Random(5)
    for p in me.polygons:
        L=math.sqrt(p.area)
        if L<reach*1.5: continue
        if T is None: T=BVHTree.FromPolygons([v.co for v in me.vertices],[tuple(q.vertices) for q in me.polygons])
        N=p.normal; t=N.orthogonal().normalized(); b=N.cross(t); hit=0.; q0=p.center+N*.03
        for k in range(rays):
            u=(k+.5)/rays; f=k*2.39996; r=math.sqrt(u); d=t*(r*math.cos(f))+b*(r*math.sin(f))+N*math.sqrt(max(0,1-u)); h=T.ray_cast(q0,d,dist)
            if h[0] is not None: hit+=1.
        m=1-hit/rays; w=min(1.,reach/L)
        for l in p.loop_indices: v=c[l,0]; c[l,:3]=m-(m-v)*w if v<m else v
    C.foreach_set('color',c.ravel()); me.update()
def bake_ao(objs,samples=24,dist=1.2,ground=None,alone=None):
    """Cycles AO into vertex colours (needs reasonably dense verts)"""
    orient_all()
    if os.environ.get('NOBAKE'): return # only the shapes, for checks: NOBAKE=directory
    sc=bpy.context.scene; sc.cycles.samples=samples; sc.cycles.use_denoising=False
    if sc.world is None: sc.world=bpy.data.worlds.new('w')
    sc.world.light_settings.distance=dist; sc.render.bake.target='VERTEX_COLORS'; t=time.time(); g=None
    if ground is not None:
        bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,ground)); g=bpy.context.object
    # what is printed on a thing throws no shade on it
    ink=[]
    for m in bpy.data.materials:
        if m.name.startswith('DECAL') and m.use_nodes:
            out=next((n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL'),None)
            if not out: continue
            was=out.inputs['Surface'].links[0].from_socket if out.inputs['Surface'].links else None; tr=m.node_tree.nodes.new('ShaderNodeBsdfTransparent'); m.node_tree.links.new(tr.outputs[0],out.inputs['Surface']); ink.append((m,out,was,tr))
    # the pieces of a city kit all lie at one place, one inside the other, together with their collision boxes: each of them must be lit by itself
    if alone is None: alone='helion' in os.path.abspath(sys.argv[0])
    rest=[(o,o.hide_render) for o in bpy.data.objects if o.type=='MESH' and o is not g] if alone else []
    for o,_ in rest: o.hide_render=True
    for o in objs:
        if o.type!='MESH' or not len(o.data.polygons): continue
        if alone:
            for e,_ in rest: e.hide_render=e is not o
        if not o.data.color_attributes: o.data.color_attributes.new('Col','BYTE_COLOR','CORNER')
        o.data.color_attributes.active_color_index=0
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
        bpy.ops.object.bake(type='AO')
        if alone: broad(o,dist)
    for o,h in rest: o.hide_render=h
    for m,out,was,tr in ink:
        m.node_tree.nodes.remove(tr)
        if was: m.node_tree.links.new(was,out.inputs['Surface'])
    if g: bpy.data.objects.remove(g)
    print('AO',len(objs),round(time.time()-t,1),flush=True)
def lightmap(objs,name,size=1024,samples=64,margin=6,bounces=5,emit_scale=1.0,world=0.0,scale=4.0,pack=0.0015,hide=()):
    """UV2 atlas shared by objs, bake DIFFUSE irradiance (no albedo), denoise, encode sqrt /scale"""
    sc=bpy.context.scene; t=time.time(); sc.cycles.samples=samples; sc.cycles.max_bounces=bounces; sc.cycles.diffuse_bounces=bounces; sc.cycles.use_denoising=False; sc.cycles.sample_clamp_indirect=6
    if sc.world is None: sc.world=bpy.data.worlds.new('w')
    sc.world.use_nodes=True; sc.world.node_tree.nodes['Background'].inputs[1].default_value=world
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        if 'LM' not in o.data.uv_layers: o.data.uv_layers.new(name='LM')
        o.data.uv_layers.active=o.data.uv_layers['LM']; o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=rad(66),island_margin=pack,area_weight=0,correct_aspect=False,scale_to_bounds=False); 
    try: bpy.ops.uv.pack_islands(rotate=True,scale=True,margin=pack,margin_method='FRACTION',shape_method='AABB')
    except Exception as e: print('pack',e)
    bpy.ops.object.mode_set(mode='OBJECT')
    im=bpy.data.images.new('LMB_'+name,size,size,float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'
    ms={m for o in objs for m in o.data.materials if m}
    for m in ms:
        n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; n.name='LMB'; m.node_tree.nodes.active=n
    sc.render.bake.target='IMAGE_TEXTURES'; sc.render.bake.use_pass_direct=True; sc.render.bake.use_pass_indirect=True; sc.render.bake.use_pass_color=False; sc.render.bake.margin=margin; sc.render.bake.use_clear=True
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'})
    a=np.array(im.pixels[:],dtype=np.float32).reshape(size,size,-1)[...,:3]; a=denoise(a)
    for m in ms: m.node_tree.nodes.remove(m.node_tree.nodes['LMB'])
    for o in objs: o.data.uv_layers.active=o.data.uv_layers[0]; o.data.uv_layers[0].active_render=True
    from PIL import Image
    e=np.sqrt(np.clip(a/scale,0,1))[::-1]; os.makedirs(LM,exist_ok=True); Image.fromarray((e*255+.5).astype(np.uint8)).save(f'{LM}/{name}.webp',quality=95,method=6)
    print('LM',name,size,round(time.time()-t,1),'mean',a.mean(0).mean(0).round(3),'max',a.max().round(2),flush=True)
def denoise(a,m=None):
    """Open Image Denoise lightmap filter on the raw float bake, chart edges extended first so black gaps never bleed in"""
    try: import pyoidn as oi
    except ImportError: return denoise_basic(np.maximum(a,0))
    from scipy import ndimage as nd
    a=np.ascontiguousarray(a.astype(np.float32)); m=(a.max(-1)>0) if m is None else m; a=np.maximum(a,0); d,i=nd.distance_transform_edt(~m,return_indices=True); f=np.ascontiguousarray(a[i[0],i[1]]); out=np.zeros_like(f); h,w,_=f.shape
    med=np.stack([nd.median_filter(f[...,c],5) for c in range(3)],-1); f=np.ascontiguousarray(np.minimum(f,med*4+.02))
    D=oi.Device(); D.commit(); F=oi.Filter(D,oi.OIDN_FILTER_TYPE_RT_LIGHTMAP); F.set_image(oi.OIDN_IMAGE_COLOR,f,oi.OIDN_FORMAT_FLOAT3,w,h); F.set_image(oi.OIDN_IMAGE_OUTPUT,out,oi.OIDN_FORMAT_FLOAT3,w,h); F.commit(); F.execute()
    return np.where((d<=8)[...,None],np.maximum(out,0),0)
from calm import calm
def denoise_basic(a):
    """edge-preserving: 3x3 median on fireflies then small bilateral in log space"""
    from scipy import ndimage as ndi
    l=np.log1p(a*8); med=np.stack([ndi.median_filter(l[...,c],3) for c in range(3)],-1); l=np.where(np.abs(l-med)>.25,med,l); g=l.mean(-1); acc=np.zeros_like(l); wt=np.zeros(g.shape)
    for dy in range(-3,4):
        for dx in range(-3,4):
            s=np.roll(l,(dy,dx),(0,1)); w=np.exp(-(dx*dx+dy*dy)/8-((s.mean(-1)-g)/.16)**2); acc+=s*w[...,None]; wt+=w
    return np.expm1(acc/wt[...,None])/8
def light(loc,energy,color=(1,.9,.75),size=.5,kind='AREA',rot=(0,0,0),sy=None):
    l=bpy.data.lights.new('L',kind); l.energy=energy; l.color=color
    if kind=='AREA': l.size=size; 
    if kind=='AREA' and sy: l.shape='RECTANGLE'; l.size_y=sy
    if kind=='POINT': l.shadow_soft_size=size
    o=bpy.data.objects.new('L',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def export(name,objs=None,ao=True):
    orient_all()
    MOD=os.environ.get('NOBAKE') or globals()['MOD']; os.makedirs(MOD,exist_ok=True)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    # strip shader graphs down to names so the GLB carries no textures
    for m in bpy.data.materials: m.use_nodes=False
    for o in bpy.data.objects:
        for k in list(o.keys()):
            if k=='cols': del o[k]
    p=f'{MOD}/{name}.glb'
    bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_active_vertex_color_when_no_material=True,export_extras=True,export_animations=False,export_normals=True,export_tangents=False,export_cameras=False,export_lights=False,export_skins=True)
    tr=sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons); print('EXPORT',name,round(os.path.getsize(p)/1e6,2),'MB',tr,'tris',flush=True)
def render(path,cam,look,lens=35,res=(720,405),samples=14,sun=(-.5,-.6,.8),sun_e=3.5,sky=(.62,.68,.72),sky_e=.7,expo=0):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); c.lens=lens; c.clip_end=60000; c.clip_start=.02; o.location=cam; o.rotation_euler=(V(look)-V(cam)).to_track_quat('-Z','Y').to_euler(); sc.camera=o
    L=None
    if sun_e: l=bpy.data.lights.new('sun','SUN'); l.energy=sun_e; l.angle=.01; L=bpy.data.objects.new('sun',l); sc.collection.objects.link(L); L.rotation_euler=V(sun).to_track_quat('Z','Y').to_euler()
    if sc.world is None: sc.world=bpy.data.worlds.new('w')
    sc.world.use_nodes=True; b=sc.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*sky,1); b.inputs[1].default_value=sky_e
    sc.render.resolution_x,sc.render.resolution_y=res; sc.render.resolution_percentage=100; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=expo; sc.render.image_settings.file_format='JPEG'; sc.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',path,round(time.time()-t,1),flush=True)
    bpy.data.objects.remove(o)
    if L: bpy.data.objects.remove(L)
def arg(k): return k in sys.argv
SCR=os.environ.get('SCR') or __import__('tempfile').gettempdir()
# ---------- baked lighting (architecture -> lightmap atlas, props -> vertex colours) ----------
def _emis(on):
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if b is None: continue
        if 'es0' not in m: m['es0']=b.inputs['Emission Strength'].default_value
        b.inputs['Emission Strength'].default_value=m['es0'] if (on is True or (on and m.get('set','A')==on)) else 0
def bake_lit(arch,props,name,size=1024,passes=(('lamp',0.0,True),),samples=64,vsamples=96,scale=4.0,world=(1,1,1),margin=.0012,dens=None,also=(),scount=None,own=False,surf=False):
    """passes: (suffix, world strength, lamps on)"""
    orient_all()
    sc=bpy.context.scene; t0=time.time(); sc.cycles.max_bounces=6; sc.cycles.diffuse_bounces=5; sc.cycles.use_denoising=False; sc.cycles.sample_clamp_indirect=5; sc.cycles.use_adaptive_sampling=False
    if sc.world is None: sc.world=bpy.data.worlds.new('w')
    sc.world.use_nodes=True; bg=sc.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(*world,1); L=[o for o in bpy.data.objects if o.type=='LIGHT']; hidden=[o for o in bpy.data.objects if o.type=='MESH' and o not in arch and o not in props and o not in also]
    for o in hidden: o.hide_render=True
    if arch:
        bpy.ops.object.select_all(action='DESELECT')
        for o in arch:
            if 'LM' not in o.data.uv_layers: o.data.uv_layers.new(name='LM')
            o.data.uv_layers.active=o.data.uv_layers['LM']; o.select_set(True); o['lm']=name
        bpy.context.view_layer.objects.active=arch[0]
        if own: # the first map already gives every face a place of its own: the light uses it too
            for o in arch: n_=len(o.data.loops)*2; u_=np.empty(n_,np.float32); o.data.uv_layers[0].data.foreach_get('uv',u_); o.data.uv_layers['LM'].data.foreach_set('uv',u_)
        if not own: bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=rad(60),island_margin=margin,area_weight=0,correct_aspect=False,scale_to_bounds=False)
        if not own: bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(rotate=True,scale=True,margin=margin,margin_method='FRACTION',shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
        print('  unwrap',round(time.time()-t0,1),flush=True)
        im=bpy.data.images.new('LMB_'+name,size,size,float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'; ms={m for o in arch for m in o.data.materials if m}
        for m in ms: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; n.name='LMB'; m.node_tree.nodes.active=n
    bk=sc.render.bake; bk.use_pass_direct=True; bk.use_pass_indirect=True; bk.use_pass_color=False; bk.margin=0; bk.use_clear=False # texels start at -1, so unlit surface is never mistaken for empty map
    from PIL import Image
    if arch and surf: # where every texel of the map lies in the room, and which way it faces
        for o in arch: o.data.uv_layers.active=o.data.uv_layers['LM']
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in arch]; bpy.context.view_layer.objects.active=arch[0]; sc.cycles.samples=1; bk.target='IMAGE_TEXTURES'; bk.normal_space='OBJECT'; geo=[]
        for ty in('POSITION','NORMAL'): im.pixels.foreach_set(np.zeros(size*size*im.channels,np.float32)); im.update(); bpy.ops.object.bake(type=ty); g=np.empty(size*size*im.channels,np.float32); im.pixels.foreach_get(g); geo.append(g.reshape(size,size,-1)[...,:3].copy())
        geo[1]=geo[1]*2-1; print('  LM geometry',geo[0].min((0,1)).round(1),geo[0].max((0,1)).round(1),round(time.time()-t0,1),flush=True)
    for pi_,(suf,ws,lamps) in enumerate(passes):
        t=time.time(); bg.inputs[1].default_value=ws; _emis(lamps)
        for l in L: l.hide_render=not (lamps is True or (lamps and l.get('set','A')==lamps))
        if arch:
            for o in arch: o.data.uv_layers.active=o.data.uv_layers['LM']
            bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in arch]; bpy.context.view_layer.objects.active=arch[0]; sc.cycles.samples=scount[pi_] if scount else samples; bk.target='IMAGE_TEXTURES'; im.pixels.foreach_set(np.full(size*size*im.channels,-1,np.float32)); im.update(); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'})
            a=np.empty(size*size*im.channels,np.float32); im.pixels.foreach_get(a); a=a.reshape(size,size,-1)[...,:3]; cov=a.max(-1)>-.5; a=denoise(a,cov); a=calm(a,cov,*geo) if surf else a; print('  coverage',round(float(cov.mean()),3)); e=np.sqrt(np.clip(a/scale,0,1))[::-1]; os.makedirs(LM,exist_ok=True); Image.fromarray((e*255+.5).astype(np.uint8)).save(f'{LM}/{name}_{suf}.webp',quality=95,method=6)
            print('  LM',name,suf,round(time.time()-t,1),'mean',a.mean().round(3),'max',a.max().round(1),flush=True)
        t=time.time(); sc.cycles.samples=vsamples; bk.target='VERTEX_COLORS'
        for o in props:
            o['lit']=1; me=o.data; nm='L'+str(pi_)
            if nm not in me.color_attributes: me.color_attributes.new(nm,'FLOAT_COLOR','CORNER')
            me.color_attributes.active_color=me.color_attributes[nm]; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'})
            ca=me.color_attributes[nm]; c=np.empty(len(ca.data)*4,np.float32); ca.data.foreach_get('color',c); c=c.reshape(-1,4); c[:,:3]=np.sqrt(np.clip(c[:,:3]/scale,0,1)); c[:,3]=1; ca.data.foreach_set('color',c.ravel())
        print('  VC',name,suf,len(props),round(time.time()-t,1),flush=True)
    for o in props:  # to compact byte colours
        for i in range(len(passes)):
            nm='L'+str(i); ca=o.data.color_attributes[nm]; n=len(ca.data)*4; c=np.empty(n,np.float32); ca.data.foreach_get('color',c); o.data.color_attributes.remove(ca); q=o.data.color_attributes.new(nm,'BYTE_COLOR','CORNER'); q.data.foreach_set('color',c)
        o.data.color_attributes.active_color_index=0
    if arch:
        for m in ms: m.node_tree.nodes.remove(m.node_tree.nodes['LMB'])
        for o in arch: o.data.uv_layers.active=o.data.uv_layers[0]; o.data.uv_layers[0].active_render=True
    for o in hidden: o.hide_render=False
    for l in L: l.hide_render=False
    _emis(True); print('BAKED',name,round(time.time()-t0,1),flush=True)
# ---------- walls with openings ----------
def wallrect(p,ax,pos,a0,a1,z0,z1,ops,m,th=.02,col=None,tile=None):
    """thin slab normal to `ax` at pos, spanning a0..a1, holes from ops [(c,w,z0,z1)]"""
    def put(a,b,c,d):
        if b-a<.004 or d-c<.004: return
        C=((pos,(a+b)/2,(c+d)/2) if ax=='x' else ((a+b)/2,pos,(c+d)/2)); D=((th,b-a,d-c) if ax=='x' else (b-a,th,d-c))
        if m: p.box(C,D,m,w=True,tile=tile)
        if col: p.colbox(C,((col,D[1],D[2]) if ax=='x' else (D[0],col,D[2])))
    H=[(max(a0,c-w/2),min(a1,c+w/2),max(z0,h0),min(z1,h1)) for c,w,h0,h1 in ops if c+w/2>a0+.01 and c-w/2<a1-.01 and h0<z1-.01 and h1>z0+.01]
    br=sorted({a0,a1}|{q for h in H for q in h[:2]}); cur=None
    for a,b in zip(br,br[1:]):
        if b-a<.004: continue
        hs=sorted((h[2],h[3]) for h in H if h[0]<=a+.001 and h[1]>=b-.001); z=z0; sp=[]
        for c,d in hs:
            if c>z: sp.append((z,c))
            z=max(z,d)
        if z<z1: sp.append((z,z1))
        if cur and cur[2]==sp: cur[1]=b
        else:
            if cur: [put(cur[0],cur[1],*q) for q in cur[2]]
            cur=[a,b,sp]
    if cur: [put(cur[0],cur[1],*q) for q in cur[2]]

import logging; logging.disable(logging.INFO)
