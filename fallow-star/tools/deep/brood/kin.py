"""Body plans for the Census. A plan is one animal built in full with more parts than any of its species wears: a part is called  group@variant:class  (tail@b:fin).
Every point also carries its `base`, the place on the body it grows from, so that the game can stretch the body and the fins, legs and horns go along at their own size.
Colours, scales, glazes and lights are painted in the game, species by species; a plan has none of its own."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
import limbs,beast,json
A=lambda *p:np.array(p,float)
CLS=['skin','fin','eye','tooth','gum','horn','lamp','glass','hair','shell','cloth','gem','string','leaf','web','iron','fur','plume','wing']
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
        worn=np.array([n.split(':')[0].partition('@')[2]==first[n.split(':')[0].partition('@')[0]] for n in s.pn]); fk=worn[s.id[s.f[:,0]]]&~getattr(s,'furf',np.zeros(len(s.f),bool)); m2=bpy.data.meshes.new('ao'); m2.from_pydata(s.v.tolist(),[],s.f[fk].tolist()); m2.update(); m2.polygons.foreach_set('use_smooth',np.ones(len(m2.polygons),bool)); o2=bpy.data.objects.new('ao',m2); bpy.context.scene.collection.objects.link(o2); s.o.hide_render=True; kit._ORI[0]=True; kit.bake_ao([o2],24,ao); c=np.ones(len(m2.loops)*4,F); m2.color_attributes['Col'].data.foreach_get('color',c); c=c.reshape(-1,4)[:,0]; li=s.f[fk].ravel(); av=np.zeros(len(s.v)); cn=np.zeros(len(s.v)); np.add.at(av,li,c); np.add.at(cn,li,1); o_=np.where(cn>0,av/np.maximum(cn,1),.5+.5*ss(0,.3,s.st[:,1])); bpy.data.objects.remove(o2); s.o.hide_render=False; [o_.__setitem__(slice(i,j),q) for i,j,q in getattr(s,'als',[])]
        s.rig(0); me=s.o.data; k=me.color_attributes['Col']; c=np.empty(len(me.loops)*4,F); k.data.foreach_get('color',c); c=c.reshape(-1,4); c[:,0]=o_[s.f.ravel()]; c[:,3]=(s.id[s.f.ravel()]+.5)/64; k.data.foreach_set('color',c.astype(F).ravel()); at=me.attributes.new('_BASE','FLOAT_VECTOR','POINT'); B=np.stack([s.base[:,0],s.base[:,2],-s.base[:,1]],1); at.data.foreach_set('vector',B.astype(F).ravel())
        pt=[]; 
        for n in s.pn: g,c=n.split(':'); g,_,v=g.partition('@'); pt.append([g,v,CLS.index(c)])
        lo,hi=s.v.min(0),s.v.max(0); own_=s.meta.pop('frame','body'); sk=np.array([pt[i][0]==own_ and CLS[pt[i][2]] in('skin','shell','glass','cloth','web','fin') for i in range(len(pt))])[s.id]; by=s.v[sk] if sk.any() else s.v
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
# ---- fish and things built like fish
class NS: pass
def fish(b,T,q=2.15,jaw=None,brow=None,gill=None,nose=None,extra=None,neck=(.50,.62),root=.35,end=None,nsp=6,h=.0125,tris=15000,pad=.06,part='body:skin',sym=True,wfix=None,nk=None):
    """T: (y, half width, up, down, middle) from the nose to the tail. jaw: y,z,ang,zm,wall,deep,tongue; brow: (x,y,z,rx,ry,rz); gill: (y,z,r,step). Gives back what the fins need"""
    o=NS(); base=body(T,q); Y=[t[0] for t in T[::-1]]; o.top=lambda y:float(np.interp(y,Y,[t[2]+t[4] for t in T[::-1]])); o.bot=lambda y:float(np.interp(y,Y,[t[4]-t[3] for t in T[::-1]])); o.wid=lambda y:float(np.interp(y,Y,[t[1] for t in T[::-1]])); o.mid=lambda y:float(np.interp(y,Y,[t[4] for t in T[::-1]]))
    def hd(x,y,z):
        a=np.abs(x); d=base(x,y,z)
        if brow: d=smin(d,ell(a,y,z,brow[:3],brow[3:]),.045)
        if gill: r=np.hypot((y-gill[0])/.80,(z-gill[1])/1.25); d=d-gill[3]*ss(gill[2]+.02,gill[2],r)*ss(gill[0]-.6*gill[2]-.03,gill[0]-.6*gill[2]+.03,y)-gill[3]*.45*np.exp(-((r-gill[2]*.78)/.02)**2)
        if nose: d=smax(d,-ell(a,y,z,nose[:3],(nose[3],nose[3]*1.2,nose[3]*.8)),.006)
        return extra(d,x,y,z) if extra else d
    y0=T[-1][0] if end is None else end; o.low=lambda p:np.asarray(p,float); jf=None; f=hd
    if jaw:
        tg=jaw.get('tongue'); f,o.low,jf=mouth(hd,jaw['y'],jaw['z'],jaw['ang'],jaw['zm'],wall=jaw.get('wall',.03),deep=jaw.get('deep',.055),k=.02,tongue=(lambda x,y,z:ell(x,y,z,tg[:3],tg[3:])) if tg else None); o.zm=jaw['zm']
    ys=np.linspace(root,y0,nsp+1); b.bone('root',(0,root,o.mid(root)),(0,neck[1] if not nk else nk[1],o.mid(neck[1] if not nk else nk[1])))
    if nk: b.chain('neck',[(0,y,o.mid(y)) for y in np.linspace(nk[1],(neck[0]+neck[1])/2,nk[0]+1)],'root'); nw=b.along('neck')
    b.bone('head',(0,(neck[0]+neck[1])/2,o.mid(neck[0])),(0,T[0][0]-.04,T[0][4]),f'neck_{nk[0]-1:02d}' if nk else 'root')
    if jaw: b.bone('jaw',(0,jaw['y'],jaw['z']),tuple(o.low((0,T[0][0]-.02,jaw['zm'](T[0][0]-.02)-.04))),'head'); b.grow('jaw',(0,jaw['y'],jaw['z']),'jaw_')
    b.chain('spine',[(0,y,o.mid(y)) for y in ys],'root'); o.sw=b.along('spine'); dl=(root-y0)/nsp
    def w(v):
        y=v[:,1]; k=ss(root+.10,root-.06,y); hh=ss(neck[0],neck[1],y); r={a:c*k for a,c in o.sw(v).items()}; j=jf(v)*hh if jf else 0; r['root']=(1-k)*(1-hh); r['head']=hh*(1-j)
        if jf: r['jaw']=j
        if nk: g=ss(nk[1]-.08,nk[1]+.08,y); [r.__setitem__(a,c*g*r['root']) for a,c in nw(v).items()]; r['root']=r['root']*(1-g)
        return wfix(v,r) if wfix else r
    o.w=w; mx=max(t[1] for t in T)+pad; up=max(t[2]+t[4] for t in T)+pad; dn=min(t[4]-t[3] for t in T)-pad
    if jaw: dn=min(dn,float(o.low((0,T[0][0],jaw['zm'](T[0][0])-.1))[2])-pad)
    L=T[0][0]-T[-1][0]; b.sculpt(part,f,(-mx,T[-1][0]-pad,dn),(mx,T[0][0]+pad,up),h,tris,sym,w=w,st=lambda v:np.stack([np.clip((T[0][0]-v[:,1])/L,0,1),np.arctan2(v[:,2]-np.interp(v[:,1],Y,[t[4] for t in T[::-1]]),np.abs(v[:,0]))/pi+.5],1)); o.y0=y0; return o
def back(b,o,part,y0,y1,L,d0=(-.25,1),d1=(-.95,.6),n=9,th=.012,rows=14,cols=40,side=1,**k):
    """a fin along the ridge of the back (side=-1: the keel), directions as (ahead, away)"""
    Y=np.linspace(y0,y1,n); f=o.top if side>0 else o.bot; R=[(0,y,f(y)*1. if abs(f(y))<.02 else f(y)*.985) for y in Y]; O=[(0,d0[0]+(d1[0]-d0[0])*i/(n-1),side*(d0[1]+(d1[1]-d0[1])*i/(n-1))) for i in range(n)]; return rayfin(b,part,R,O,L,th,None,o.w,rows,cols,**k)
def spikes(b,o,part,ys,L,r,lean=-.13,side=1,k=7,off=0.):
    for i,y in enumerate(ys): l=L(i/(max(1,len(ys)-1))) if callable(L) else L; z=o.top(y) if side>0 else o.bot(y); b.spike(part,(off,y,z-side*.02),(off,y+lean*l/.24,z+side*l),r,(0,-.03*side,.02),k,6,o.w,.8)
def tails(b,o,k=1.,vs='abcde',up=0.,parent=None,rows=1.):
    """the usual five tails on the stump at the end of the body: fan, crescent, round, veil, whip"""
    y=o.y0; z=o.mid(y)+up; h=(o.top(y)-o.bot(y))*.42; P=parent or [x[0] for x in b.bones if x[0].startswith('spine_')][-1]; s=[(0,y+.02*k,z+h),(0,y-.01*k,z+h*.5),(0,y-.02*k,z),(0,y-.01*k,z-h*.5),(0,y+.02*k,z-h)]; R=lambda n:max(8,int(n*rows))
    if 'a' in vs: rayfin(b,'tail@a:fin',s,[(0,-.62,.80),(0,-.9,.38),(0,-1,.0),(0,-.9,-.38),(0,-.62,-.80)],lambda u:.40*k*(.62+.38*abs(2*u-1)**1.3),.012*k,'taila',P,R(20),R(36),.03,1.,2)
    if 'b' in vs: rayfin(b,'tail@b:fin',s,[(0,-.34,.95),(0,-.72,.62),(0,-1,.0),(0,-.72,-.62),(0,-.34,-.95)],lambda u:.62*k*(.16+.84*abs(2*u-1)**1.7),.012*k,'tailb',P,R(24),R(40),.02,1.,2,sweep=(0,-.30,0))
    if 'c' in vs: rayfin(b,'tail@c:fin',s,[(0,-.70,.72),(0,-.93,.34),(0,-1,.0),(0,-.93,-.34),(0,-.70,-.72)],lambda u:.34*k*(.80+.20*math.sin(u*pi)),.012*k,'tailc',P,R(18),R(34),.02,1.,2)
    if 'd' in vs: rayfin(b,'tail@d:fin',s,[(0,-.60,.55),(0,-.86,.30),(0,-1,.0),(0,-.86,-.30),(0,-.60,-.55)],lambda u:1.05*k*(.55+.45*math.sin(u*pi*3+.4)),.010*k,'taild',P,R(34),R(44),.09,2.2,4,edge=.05,sweep=(0,-.2,-.12))
    if 'e' in vs: rayfin(b,'tail@e:fin',s,[(0,-.90,.30),(0,-.96,.18),(0,-1,.0),(0,-.96,-.18),(0,-.90,-.30)],lambda u:.95*k*(.10+.90*math.exp(-((u-.5)/.13)**2)),.012*k,'taile',P,R(30),R(34),.02,1.,3)
    if 'f' in vs: rayfin(b,'tail@f:fin',s,[(0,-.30,1.),(0,-.80,.55),(0,-1,.0),(0,-.92,-.36),(0,-.80,-.6)],lambda u:.70*k*(1-.72*u**.7+.10*math.sin(u*pi)),.016*k,'tailf',P,R(22),R(36),.02,1.,2,sweep=(0,-.25,.05))
    for v in vs: auto(b,{'tail'+v:'tail'})
def dent(b,o,n,tip,run,x1,La,Lb=None,lift=.004,ra=.17,rb=.085,low_=True,skipb=2,hw='head',jw='jaw'):
    """teeth along the edge of both jaws: variant a short, variant b long"""
    U=[];D=[]
    for i in range(n): t=i/(n-1); y=tip-run*t; x=x1*max(t,.02)**.55; z=float(o.zm(y)); U.append((x*.92,y-.006,z+lift)); D.append(tuple(o.low((x*.88,y-.012,z-lift))))
    d=[(.12,.18,-1)]*n; e=[(.1,.35,1)]*n; teeth(b,'tooth@a:tooth',U,d,lambda t:La*(1-.45*t),ra,hw); teeth(b,'tooth@a:tooth',D,e,lambda t:La*.9*(1-.4*t),ra,jw)
    if Lb: teeth(b,'tooth@b:tooth',U[::skipb],d[::skipb],lambda t:Lb*(1-.35*t),rb,hw,bend=.22); teeth(b,'tooth@b:tooth',D[1::skipb+1],e[1::skipb+1],lambda t:Lb*1.15*(1-.3*t),rb,jw,bend=.2)
def lure(b,p,k=1.,parent='head',pts=((0,.0,0),(0,.16,.24),(0,.42,.30),(0,.62,.18)),part='lure@a',ball=.040):
    P=[A(*p)+A(*q)*k for q in pts]; feel(b,part+':string','lure',P,.011*k,.005*k,parent,3); b.at=A(*p); d=unit(P[-1]-P[-2]); b.ball(part+':lamp',tuple(P[-1]+d*ball*.6*k),ball*k,16,10,'lure_02',1.2,sq=(1,1,1.25)); b.at=None; auto(b,{'lure':'lure'})

def rope(P,R,k=.03):
    """a skin round a line with changing thickness"""
    P=[tuple(map(float,p)) for p in P]
    def f(x,y,z):
        d=rc(x,y,z,P[0],P[1],R[0],R[1])
        for i in range(1,len(P)-1): d=smin(d,rc(x,y,z,P[i],P[i+1],R[i],R[i+1]),k)
        return d
    return f
def own(b,n0,n1=None):
    """these parts belong to the body and are stretched with it"""
    for p in b.parts[n0:n1]: p['b']=p['v'].copy()
def fluke(b,part,o,k,name='fluke',parent=None):
    """a tail that lies flat, as whales have it"""
    P=parent or [x[0] for x in b.bones if x[0].startswith('spine_')][-1]; y,z=o.y0,o.mid(o.y0); X=np.linspace(-1,1,13); rayfin(b,part,[(x*.045*k,y+.02*k-.03*k*(1-abs(x)),z) for x in X],[(x*1.1,-.42-.5*(1-abs(x)),0) for x in X],lambda u:.62*k*(.30+.70*abs(2*u-1)**.9),.030*k,name,P,20,44,wave=.0,nb=2,sweep=(0,-.30,0),edge=.015); auto(b,{name:'tail'})
def leaves(b,part,at,w,n,L,seed=0,spread=(1.,1.,1.),bias=(0,0,0),wide=.35):
    """loose lappets, like torn weed, on points of the body"""
    rg=np.random.default_rng(seed)
    for q in at:
        d=unit(rg.normal(size=3)*np.array(spread)+np.array(bias)); l=L*(.6+.8*rg.random()); s=unit(np.cross(d,rg.normal(size=3))); r=np.linspace(0,1,n)[:,None]; c=np.linspace(-1,1,5)[None]; nn=np.cross(d,s); W=wide*l*np.sin(np.clip(r*1.05+.06,0,1)*pi)**.7*(1+.18*np.sin(r*21+rg.random()*6)); P=A(*q)+d*(l*r)[...,None]+s*(W*c*.5)[...,None]+nn*(.12*l*np.sin(r*5+rg.random()*6)*r+.05*l*c*c)[...,None]; b.at=A(*q); b.sheet(part,P,.05*l/n,w,.7); b.at=None
def armw(names,L,n,at,ax='y'):
    """weights of a web between several arms that spread from a point: names {chain: angle}, L length, n bones"""
    def w(v):
        d=v-A(*at); an=np.arctan2(d[:,0],d[:,2] if ax=='y' else d[:,1]); l=np.linalg.norm(d,axis=1); q={}; tot=0
        for nm,a in names.items():
            da=np.abs((an-a+pi)%(2*pi)-pi); k=ss(2.2*pi/len(names),.0,da); t=l/L*n
            for j in range(n): u=k*np.clip(1-np.abs(t-(j+.5)),0,1); u=np.where((j==0)&(t<.5),k,u); u=np.where((j==n-1)&(t>n-.5),k,u); q[f'{nm}_{j:02d}']=u; tot=tot+u
        return {k:c/np.maximum(tot,1e-6) for k,c in q.items()}
    return w
def shellcoil(turns,r0,r1,wid,n=120,k=28,ribs=0.,rib_n=30,sh=1.,rise=0.,flare=1.,sq=2.,spine=0.,spine_n=14):
    """a coiled shell as rows of sections, wound in the plane y-z, mouth at the front below; returns sections, centre line, radii"""
    t=np.linspace(0,1,n); th=-turns*2*pi*(1-t); R=r0*(r1/r0)**t; a=np.linspace(0,2*pi,k,endpoint=False); S=[]; C=[]
    for i in range(n):
        d=A(0,math.sin(th[i]),-math.cos(th[i])) ; c=d*R[i]+A(rise*(1-t[i]),0,0); w=R[i]*wid*(1+(flare-1)*ss(.93,1.,t[i])); rb=1+ribs*abs(math.sin(t[i]*rib_n*pi))**1.5; C.append(c); row=[]
        for q in a:
            cx,cy=math.cos(q),math.sin(q); e=(abs(cx)**sq+abs(cy)**sq)**(-1/sq); sp=1+spine*max(0,math.cos(q))**14*max(0,math.sin(t[i]*spine_n*2*pi))**2; row.append(c+(d*cx*e*sp+A(1,0,0)*cy*e*sh)*w*rb)
        S.append(row)
    return np.array(S),np.array(C),R
# ---- animals in armour
def limb(b,part,name,P,r,parent,group,**k):
    b.at=A(*P[0]); seglimb(b,part,name,P,r,parent,**k); b.at=None; auto(b,{name:group})
def pincer(b,part,at,d,up,L,W,hand,name,group,root,teeth_=6,slim=1.,hook=.25,spread=.32,flat=.62):
    """a claw: a palm, a fixed finger, and a finger that moves on a bone of its own. root: the point the whole limb starts from"""
    at=A(*at); d=unit(A(*d)); s=unit(np.cross(d,A(*up))); u=np.cross(s,d); b.at=A(*root); t=np.linspace(0,1,12); pr=np.interp(t,[0,.12,.35,.65,.88,1],[.30,.62,.98,1.,.80,.50])*W*slim; pc=[at+d*L*.52*q for q in t]; b.tube(part+':shell',np.array(pc),pr,18,hand,1.,flat=pr*flat,up=u)
    def fin(o0,sgn,wt,ln,wd):
        q=np.linspace(0,1,15); C=np.array([o0+d*ln*x+u*sgn*W*(hook*2.2*math.sin(x*pi*.80)*(1-x*.55)-.16*x) for x in q]); R=wd*(1-q**1.6*.93); b.tube(part+':shell',C,R,12,wt,.9,flat=R*.62,up=u)
        for i in range(teeth_): x=int(2+i*11/teeth_); b.ball(part+':tooth',tuple(C[x]-u*sgn*R[x]*.80),R[x]*(.42 if i%2 else .58),7,5,wt,.4)
    fin(at+d*L*.44-u*W*.42*slim,-1,hand,L*.56,W*.42*slim); h=at+d*L*.42+u*W*.50*slim; b.bone(name,tuple(h),tuple(h+d*L*.55),hand); fin(h,1,name,L*.55,W*.38*slim); b.at=None; b.grow(name,root,group); b.meta.setdefault('snap',[]).append(name)
def segs(b,part,Q,names,lap=.35,k=40,lip=.10,belly_=.55,teeth_=0,sq=2.3,dens=1.):
    """overlapping hoops: Q rows (y, z, half width, height, depth); one hoop between each pair, stiff on its own bone"""
    Q=[A(*q) for q in Q]; a=np.linspace(0,2*pi,k,endpoint=False)
    for i in range(len(Q)-1):
        S=[]
        for t,e in((-.10,.80),(0,.93),(.12,.99),(.35,1.02),(.7,1.03),(1.0,1.03+lip),(1.+lap*.6,1.03+lip*1.15),(1.+lap*.55,1.0),(1.0,.90)):
            q=Q[i]+(Q[min(i+1,len(Q)-1)]-Q[i])*t; row=[]
            for g in a: c,s=math.cos(g),math.sin(g); m=(abs(c)**sq+abs(s)**sq)**(-1/sq); ext=1+(teeth_*max(0,math.cos(g*9))**3*.10 if t>=1 and s>0 else 0); h=q[3] if s>0 else q[4]*(belly_ if t>.95 else 1); row.append((c*m*q[2]*e,q[0]+(Q[i+1][0]-Q[i][0])*0-(.03*abs(c)*q[2] if t>.9 else 0),q[1]+s*m*h*e*ext))
            S.append(row)
        S=np.array(S); st=np.stack(np.broadcast_arrays(((i+np.clip(np.linspace(0,1,9),0,1))/(len(Q)-1))[:,None],(.5+.5*np.sin(a))[None]),-1).reshape(-1,2); loft(b,part,S,names[i],dens,st,True); own(b,len(b.parts)-1)
def stalkeye(b,at,d,L,r,parent,group='eye'):
    at=A(*at); d=unit(A(*d)); b.at=at; b.tube('eye:skin',path([at,at+d*L*.5,at+d*L],7),np.linspace(r*.62,r*.55,7),9,parent,.6); b.ball('eye:eye',tuple(at+d*(L+r*.5)),r,20,12,parent,1.3,ax=tuple(unit(d+A(.3*np.sign(at[0]+1e-6),.4,0)))); b.at=None
def feelers(b,part,name,at,d,L,r,parent,group,n=4,droop=.3,out=.4,rings=26,seg_=30):
    at=A(*at); d=unit(A(*d)); P=[at,at+d*L*.33+A(np.sign(at[0])*out*.10*L,0,.05*L),at+d*L*.68+A(np.sign(at[0])*out*.32*L,0,-.02*L*droop),at+d*L+A(np.sign(at[0])*out*.62*L,0,-droop*L*.4)]; b.at=at; feeler(b,part,name,P,r,r*.18,parent,n,6,seg_,.6,rings); b.at=None; auto(b,{name:group})

# ---- things that drift: +Z is up
def rim(b,n,R,z,parent='root',name='rim',nb=2,L=.5,drop=.2):
    """n petals of bones round a bell, from the shoulder to the hem"""
    for i in range(n): a=i/n*2*pi; d=A(math.sin(a),math.cos(a),0); b.chain(f'{name}_{i:02d}x',[d*(R*(1-L)+R*L*j/nb)+A(0,0,z-drop*j/nb) for j in range(nb+1)],parent)
def rimw(n,R,L,nb=2,name='rim',parent='root',z=None):
    """weights: the middle of the bell keeps still, the hem follows its petals"""
    def w(v):
        r=np.hypot(v[:,0],v[:,1]); a=np.arctan2(v[:,0],v[:,1])/(2*pi)*n; q={}; k=ss(R*(1-L)*.7,R*(1-L*.35),r); q[parent]=1-k; g=ss(R*(1-L*.5)-.12*R,R*(1-L*.5)+.12*R,r)
        for i in range(n): d=np.abs((a-i+n/2)%n-n/2); m=np.clip(1-d,0,1); m=m*m*(3-2*m); q[f'{name}_{i:02d}x_00']=k*m*(1-g if nb>1 else 1); (nb>1) and q.__setitem__(f'{name}_{i:02d}x_01',k*m*g)
        return q
    return w
def bowl(b,part,prof,inner,w,k=112,lap=0,lapd=.06,rib=0.,ribn=16,twist=0.,dens=1.,sq=2.,wob=.01,seed=0):
    """a turned bell with thickness; prof: (radius, height) from the crown to the hem, inner: the same for the inside. s crown to hem, t round"""
    P=path([(r,0,z) for r,z in prof],30); I=path([(r,0,z) for r,z in inner],16)[::-1]; a=np.linspace(0,2*pi,k,endpoint=False); rows=[]; st=[]; rg=np.random.default_rng(seed); ph=rg.uniform(0,6,4)
    for j,(q,s) in enumerate([(p,i/29) for i,p in enumerate(P)]+[(p,1-i/15) for i,p in enumerate(I)]):
        e=ss(.55,1.,s); r=max(q[0],.002)*(1+rib*np.abs(np.cos(a*ribn/2))**.8*ss(.1,.6,s)*(1 if j<30 else .3)+wob*(np.sin(a*3+ph[0])+np.sin(a*5+ph[1]))*s); m=(np.abs(np.cos(a))**sq+np.abs(np.sin(a))**sq)**(-1/sq); z=q[2]+(lapd*np.abs(np.cos(a*lap/2))**.7*e**3 if lap else 0); rows.append(np.stack([np.sin(a+twist*s)*r*m,np.cos(a+twist*s)*r*m,z*np.ones(k)],1)); st.append(np.stack([np.full(k,s),np.arange(k)/k],1))
    loft(b,part,np.array(rows),w,dens,np.vstack(st),True); own(b,len(b.parts)-1); return P
def hang(b,part,name,at,L,r0,r1,parent,group,n=6,k=5,seg_=26,wob=.05,seed=0,dens=.5,strings=1,spread=.03,beads=0,rings=0):
    """a bundle of threads on one chain of bones"""
    rg=np.random.default_rng(seed); at=A(*at); C=[at+A(wob*L*math.sin(i*1.1+seed)*.5*(i/n),wob*L*math.cos(i*1.3+seed*2)*.5*(i/n),-L*i/n) for i in range(n+1)]; b.chain(name,C,parent); w=b.along(name); b.at=at; Q=path(C,seg_); t=np.linspace(0,1,seg_)
    for j in range(strings):
        o=A(rg.normal()*spread,rg.normal()*spread,0) if strings>1 else A(0,0,0); l=1-.35*rg.random() if strings>1 else 1.; X=at+(Q-at)*l+o*(.3+t[:,None]*2)+np.stack([np.sin(t*9+j*2.1+seed)*wob*.25*L*t,np.cos(t*8+j+seed)*wob*.25*L*t,0*t],1); R=(r0+(r1-r0)*t**.7)*(1+(.5*np.maximum(0,np.sin(t*rings*2*pi))**4 if rings else 0)); b.tube(part,X,R,k,w,dens)
        for q in range(beads): i=int((q+1)/(beads+1)*(seg_-1)); b.ball(part.split(':')[0]+':lamp',tuple(X[i]),R[i]*2.6,8,6,w,.35)
    b.at=None; auto(b,{name:group})
def lace(b,part,name,at,d,L,W,parent,group,n=6,rows=46,cols=11,ruff=.5,seed=0,dens=.8,turns=9.):
    """an arm of the mouth: a ribbon whose two edges are far too long for it"""
    at=A(*at); d=unit(A(*d)); C=[at+d*L*.10*math.sin(i/n*pi)+A(0,0,-L*i/n)+d*L*.06*i/n for i in range(n+1)]; b.chain(name,C,parent); Q=path(C,rows); t=np.linspace(0,1,rows)[:,None]; u=np.linspace(-1,1,cols)[None]; s=unit(np.cross(d,A(0,0,1))); wd=W*np.sin(np.clip(t*.93+.07,0,1)*pi)**.6*(1-.55*t); e=np.abs(u)**1.6; ph=t*turns*2*pi+seed; P=Q[:,None]+s*(wd*u)[...,None]+d*(wd*e*ruff*np.sin(ph+u*1.2))[...,None]+A(0,0,1)*(wd*e*ruff*.45*np.cos(ph*1.7+u))[...,None]+s*(wd*e*ruff*.35*np.cos(ph*2.3))[...,None]; b.at=at; b.sheet(part,P,.010*W/.12*(1-.6*np.abs(u))*np.ones_like(t),b.along(name),dens,np.stack(np.broadcast_arrays(t,np.abs(u)*.92+.04),-1)); b.at=None; auto(b,{name:group})
