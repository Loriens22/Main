"""Body plans for the Census. A plan is one animal built in full with more parts than any of its species wears: a part is called  group@variant:class  (tail@b:fin).
Every point also carries its `base`, the place on the body it grows from, so that the game can stretch the body and the fins, legs and horns go along at their own size.
Colours, scales, glazes and lights are painted in the game, species by species; a plan has none of its own."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
import limbs,beast,json
A=lambda *p:np.array(p,float)
CLS=['skin','fin','eye','tooth','gum','horn','lamp','glass','hair','shell','cloth','gem','string','leaf','web','iron']
class Brood(Beast):
    def __init__(s,name,gait='fish',**meta): super().__init__(name); s.meta=dict(gait=gait,**meta); s.at=None; s.gb={}
    def add(s,part,v,f,n=None,st=None,w=None,dens=1.,base=None):
        p=super().add(part,v,f,n,st,w,dens); b=s.at if s.at is not None else base; p['b']=p['v'].copy() if b is None or (isinstance(b,str) and b=='self') else np.broadcast_to(np.asarray(b,float),p['v'].shape).copy(); return p
    def sheet(s,part,P,th,w=None,dens=1.,st=None):
        p=super().sheet(part,P,th,w,dens,st); P=np.asarray(P,float)
        if s.at is None: a,c=P.shape[:2]; r=np.broadcast_to(P[:1],P.shape).reshape(-1,3); p['b']=np.vstack([r,r])
        return p
    def tube(s,part,pts,*a,**k): p=super().tube(part,pts,*a,**k); (s.at is None) and p.update(b=np.broadcast_to(np.asarray(pts,float)[0],p['v'].shape).copy()); return p
    def ball(s,part,c,*a,**k): p=super().ball(part,c,*a,**k); (s.at is None) and p.update(b=np.broadcast_to(np.asarray(c,float),p['v'].shape).copy()); return p
    def mirror(s,frm=0):
        n=len(s.parts); super().mirror(frm)
        for i,q in enumerate(s.parts[n:]): q['b']=s.parts[frm+i]['b']*[-1,1,1]
    def grow(s,bones,at,group):
        """these bones belong to a group and start from a point of the body"""
        for x in ([bones] if isinstance(bones,str) else bones): s.gb[x]=(group,[float(q) for q in at])
    def breed(s,angle=66,ao=.5,size=1024,margin=.0022):
        s.mesh(); s.base=np.concatenate([p['b'] for p in s.parts]); s.unwrap(angle,margin); first={}
        for n in s.pn: g,_,v=n.split(':')[0].partition('@'); first.setdefault(g,v)
        worn=np.array([n.split(':')[0].partition('@')[2]==first[n.split(':')[0].partition('@')[0]] for n in s.pn]); fk=worn[s.id[s.f[:,0]]]; m2=bpy.data.meshes.new('ao'); m2.from_pydata(s.v.tolist(),[],s.f[fk].tolist()); m2.update(); m2.polygons.foreach_set('use_smooth',np.ones(len(m2.polygons),bool)); o2=bpy.data.objects.new('ao',m2); bpy.context.scene.collection.objects.link(o2); s.o.hide_render=True; kit._ORI[0]=True; kit.bake_ao([o2],24,ao); c=np.ones(len(m2.loops)*4,F); m2.color_attributes['Col'].data.foreach_get('color',c); c=c.reshape(-1,4)[:,0]; li=s.f[fk].ravel(); av=np.zeros(len(s.v)); cn=np.zeros(len(s.v)); np.add.at(av,li,c); np.add.at(cn,li,1); o_=np.where(cn>0,av/np.maximum(cn,1),.5+.5*ss(0,.3,s.st[:,1])); bpy.data.objects.remove(o2); s.o.hide_render=False
        s.rig(0); me=s.o.data; k=me.color_attributes['Col']; c=np.empty(len(me.loops)*4,F); k.data.foreach_get('color',c); c=c.reshape(-1,4); c[:,0]=o_[s.f.ravel()]; c[:,3]=(s.id[s.f.ravel()]+.5)/64; k.data.foreach_set('color',c.astype(F).ravel()); at=me.attributes.new('_BASE','FLOAT_VECTOR','POINT'); B=np.stack([s.base[:,0],s.base[:,2],-s.base[:,1]],1); at.data.foreach_set('vector',B.astype(F).ravel())
        pt=[]; 
        for n in s.pn: g,c=n.split(':'); g,_,v=g.partition('@'); pt.append([g,v,CLS.index(c)])
        lo,hi=s.v.min(0),s.v.max(0); sk=np.array([CLS[pt[i][2]] in('skin','shell','glass') and pt[i][0]=='body' for i in range(len(pt))])[s.id]; by=s.v[sk] if sk.any() else s.v
        # where the middle of the body runs, seen from the side: twelve stations along it
        ax=s.meta.pop('axis','y'); j=1 if ax=='y' else 2; o=2 if ax=='y' else 1; q0,q1=by[:,j].min(),by[:,j].max(); Q=np.linspace(q0,q1,13); mid=[]; rad=[]
        for i in range(13): m=np.abs(by[:,j]-Q[i])<(q1-q0)/16; b_=by[m] if m.any() else by; mid.append(float((b_[:,o].min()+b_[:,o].max())/2)); rad.append([float(np.abs(b_[:,0]).max()),float((b_[:,o].max()-b_[:,o].min())/2)])
        M=dict(parts=pt,axis=ax,y0=float(q0),y1=float(q1),mid=[round(x,4) for x in mid],rad=[[round(a,4) for a in r] for r in rad],lo=[round(float(x),4) for x in lo],hi=[round(float(x),4) for x in hi],bones={k:[g,[round(q,4) for q in a]] for k,(g,a) in s.gb.items()},**s.meta)
        s.o['kin']=json.dumps(M,separators=(',',':')); s.export()
    def export(s):
        kit._ORI[0]=True
        for m in bpy.data.materials: m.use_nodes=False
        p=f'{kit.MOD}/y_{s.name}.glb'; bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',export_yup=True,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_normals=True,export_skins=True,export_influence_nb=4,export_def_bones=False,export_extras=True,export_attributes=True); print('EXPORT',s.name,round(os.path.getsize(p)/1e6,2),'MB',len(s.f),'tris',len(s.bones),'bones',s.pn,round(time.time()-s.t0,1),'s',flush=True)
# ---- pieces most plans need
def eye(b,c,r,out,w='head',lid=0.,k=26,n=16,part='eye:eye',group=None):
    """a wet ball with a lid of skin round it; s runs from the pupil outwards"""
    c=A(*c); out=unit(A(*out)); b.ball(part,c,r,k,n,w,1.6,ax=out)
    if lid: # a fleshy ring, thicker above
        u=unit(np.cross(out,[0,1,.2])); v=np.cross(out,u); a=np.linspace(0,2*pi,29); up=np.array([max(0,(u*math.cos(q)+v*math.sin(q))[2]) for q in a]); R=np.stack([c+out*(r*(.30-.10*up[i]))+(u*math.cos(q)+v*math.sin(q))*r*(.98) for i,q in enumerate(a)]); keep=b.at; b.at=c; b.tube(part.replace(':eye',':skin'),R,r*lid*(.55+.6*up),8,w,.7); b.at=keep
def teeth(b,part,pts,dirs,L,r,w,k=6,n=5,bend=.12,every=1):
    P=np.asarray(pts,float); D=np.asarray(dirs,float)
    for i in range(0,len(P),every): l=L(i/(max(1,len(P)-1))) if callable(L) else L; d=unit(D[i]); b.spike(part,P[i]-d*l*.12,P[i]+d*l,r*l if r<1 else r,A(0,bend*l,0) ,k,n,w,.75,.8)
def rayfin(b,part,root,out,L,th,name,parent,rows=16,cols=30,wave=.04,ripple=1.5,nb=2,phase=0.,sweep=(0,0,0),edge=.03,spiny=0.,dens=1.):
    """a fin on a row of root points: the membrane sags between spines when spiny"""
    R=path(root,cols); O=unit(path(out,cols)); u=np.linspace(0,1,cols)[None]; v=np.linspace(0,1,rows)[:,None]; l=np.vectorize(L)(u); N=unit(np.cross(np.gradient(R,axis=0),O)); e=1+edge*np.sin(u*37+phase)*v**4-spiny*(.5+.5*np.cos(u*2*pi*round(cols/4)))*v**3; P=R[None]-O[None]*th*1.5*(1-v)[...,None]+O[None]*(l*v*e)[...,None]+np.array(sweep)*(l*v**1.8)[...,None]+N[None]*(wave*l*v**1.2*np.sin(u*ripple*2*pi+phase+v*2.2))[...,None]; m=cols//2
    if name: b.chain(name,[P[int(round(k*(rows-1)/nb)),m] for k in range(nb+1)],parent); al=b.along(name)
    def w(x):
        pw=parent if callable(parent) else (lambda q:{parent:np.ones(len(q))}); o0=pw(x)
        if not name: return o0
        o=al(x); r=np.min(np.linalg.norm(x[:,None]-R[None,::2],axis=2),axis=1); k=ss(.02,.35,r/max(float(l.max()),1e-6)); o={a:c*k for a,c in o.items()}; [o.__setitem__(a,o.get(a,0)+c*(1-k)) for a,c in o0.items()]; return o
    s_,t_=np.broadcast_arrays(u,v); p=b.sheet(part,P,th*(1-.85*v)*np.ones_like(u),w,dens,np.stack([s_,t_],-1)); return P
def paired(b,part,root,span,back,L,chord,th,name,parent,**k):
    """a fin on a stalk, right side; everything of it hangs on the root point"""
    b.at=A(*root); P=flipper(b,part,root,span,back,L,chord,th,name,parent=parent,**k); b.at=None; return P
def feel(b,part,name,pts,r0,r1,parent,n=3,k=6,seg_=16,dens=.7): P=path(pts,seg_); C=[P[int(round(i*(seg_-1)/n))] for i in range(n+1)]; b.chain(name,C,parent); t=np.linspace(0,1,seg_); b.tube(part,P,r0+(r1-r0)*t**.8,k,b.along(name),dens)
def lr(b,n0,groups=()):
    """the left half: bones and parts"""
    mirror_bones(b); b.mirror(n0)
    for k,(g,p) in list(b.gb.items()):
        if '_R' in k: b.gb[b.other(k)]=(g,[-p[0],p[1],p[2]])
def auto(b,groups):
    """bones of a chain start at its first joint: {chain: group}"""
    for ch,g in groups.items():
        L=[x for x in b.bones if x[0]==ch or (x[0].startswith(ch+'_') and x[0][len(ch)+1:].isdigit())]
        for x in L: b.grow(x[0],L[0][1],g)
