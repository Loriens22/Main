"""The rocks of Vespera. vesper.py [NAMES...] : sculpts (all without names) into raw/vesper/NAME.npz; vesper.py join: puts the kit together, raw/verock.glb and public/tex/ve_bake_n.webp. The workshop is that of Cindervale (cinder.py)."""
import cinder as C; from cinder import *; from sculpt import ell,rc,smin,smax
OUT=C.OUT=os.path.join(ROOT,'raw','vesper'); os.makedirs(OUT,exist_ok=True)
D=lambda r:[Shard(r,(0,0),1,1,5)]
def solid(name,seed,body,lo,hi,facets,crack,lay=None,j=.3): r=np.random.default_rng(seed); return Rock(name,D(r),lo,hi,seed,j,facets,crack,lay,extra=lambda d,x,y,z:body(x,y,z))
def skittle(x,y,z,H,R,lean=(0,0),c=(0,0),head=1.,seed=0):
    """belly, neck and round head, all worn"""
    t=z/H; cx,cy=c[0]+lean[0]*z*t,c[1]+lean[1]*z*t; r=np.hypot(x-cx,y-cy); pr=np.interp(t,[-.2,0,.10,.26,.42,.58,.68,.74,.82,.90,.96,1.0],np.array([1.10,1.0,1.02,1.08,.96,.62,.44,.42,.54*head,.52*head,.36*head,.02])*R); s=np.abs(np.gradient(np.interp(np.linspace(0,1,50),[0,.26,.42,.58,.68,.82,.96,1],[1,1.08,.96,.62,.44,.54,.36,.02])*R/H*50)).max(); return (r-pr)*np.where(t>.9,.55,.88)+.0*s
def rings(x,y,z,k,a,seed): return a*np.abs(np.sin(z*k+1.4*noise(x,y,z,.35,seed)+.6*noise(x,y,z,1.1,seed+1)))
def pock(x,y,z,f,a,seed): n=noise(x,y,z,f,seed); return a*ss(.28,.62,n)
def pill_a():
    def b(x,y,z): d=skittle(x,y,z,7.4,1.75,(.05,.0)); d=smin(d,ell(x,y,z,(0,0,-.2),(2.6,2.4,.9)),.9); return d+rings(x,y,z,3.1,.07,1)+pock(x,y,z,1.3,.20,3)+pock(x,y,z,3.2,.09,4)+.16*noise(x,y,z,.42,5)
    return solid('pill_a',201,b,(-3.2,-3,-.8),(3.4,3,8.2),((2.2,.10,1.4),(.8,.05,1.2),(.3,.018,1.)),(2.6,.16,1.6))
def pill_b():
    """one whose head has come off and lies beside it"""
    def b(x,y,z): d=skittle(x,y,z,6.0,1.5,(-.06,.02)); d=smax(d,(z-3.95+.35*x+.2*y)*.9,.12); h=ell(x,y,z,(2.5,.6,.62),(1.0,.9,.80)); d=np.minimum(smin(d,ell(x,y,z,(0,0,-.2),(2.2,2.1,.8)),.8),h); return d+rings(x,y,z,3.4,.06,11)+pock(x,y,z,1.5,.18,13)+pock(x,y,z,3.5,.08,14)+.13*noise(x,y,z,.5,15)
    return solid('pill_b',202,b,(-2.6,-2.6,-.7),(3.9,2.6,5.0),((1.9,.10,1.4),(.7,.045,1.2),(.28,.016,1.)),(2.2,.15,1.6))
def pill_c():
    def b(x,y,z): d=smin(skittle(x,y,z,9.6,2.0,(.03,.02),(-1.0,0)),skittle(x,y,z,7.0,1.6,(.10,-.03),(1.5,.5),1.1),1.1); d=smin(d,ell(x,y,z,(0,0,-.2),(3.7,2.9,1.0)),1.0); return d+rings(x,y,z,2.6,.08,21)+pock(x,y,z,1.1,.24,23)+pock(x,y,z,2.8,.10,24)+.18*noise(x,y,z,.36,25)
    return solid('pill_c',203,b,(-4.4,-3.4,-.9),(4.8,3.6,10.4),((2.6,.12,1.4),(.9,.06,1.2),(.34,.02,1.)),(3.0,.18,1.6))
def columns(name,seed,R,H,size,lean,cap,box):
    """heads of basalt columns: six-sided posts side by side, each broken off at its own height"""
    r=np.random.default_rng(seed); P=[]
    for i in range(-9,10):
        for j in range(-9,10):
            x=(i+.5*(j&1))*size*1.0+r.normal()*size*.07; y=j*size*.866+r.normal()*size*.07
            if (x/R[0])**2+(y/R[1])**2<1: P.append((x,y,H*max(.10,(1-((x/R[0])**2+(y/R[1])**2)**.8))*r.uniform(.62,1.08),r.normal()*.10,r.normal()*.10))
    P=np.array(P); K=cKDTree(P[:,:2])
    def b(x,y,z):
        X=x-lean[0]*z; Y=y-lean[1]*z; q=np.stack([X.ravel(),Y.ravel()],1); d,i=K.query(q,k=2); p0,p1=P[i[:,0]],P[i[:,1]]; m=(p0[:,:2]+p1[:,:2])/2; n=unit(p1[:,:2]-p0[:,:2]); sd=np.einsum('ij,ij->i',q-m,n); u=q-p0[:,:2]; zz=z.ravel(); seg=np.sin(zz*2.6+p0[:,0]*9)*.03+np.where(np.abs(((zz+p0[:,1]*3)/1.35)%1-.5)>.47,.05,0); top=p0[:,2]+u[:,0]*p0[:,3]+u[:,1]*p0[:,4]+.06*np.cos(np.hypot(u[:,0],u[:,1])/size*9); out=np.maximum(sd+.045,0)*0+np.where(sd>-.05,-.0,0); lo=np.maximum(zz-top,-(-sd-.0)+ -.0); e=np.maximum(zz-top,(sd*0-1)*9); ex=np.hypot(X/R[0],Y/R[1]).ravel(); ed=(ex-1.02-.05*np.sin(np.arctan2(Y,X).ravel()*7))*min(R)
        e=np.maximum(zz-top,ed+seg); gap=-(np.abs(sd)-.035); e=np.maximum(e,np.where(zz<top,gap*.9-.0,e)*1.) ; return e.reshape(x.shape)
    return Rock(name,D(r),box[0],box[1],seed,.2,((1.6,.05,2.),(.55,.028,1.6),(.2,.012,1.)),None,None,extra=lambda d,x,y,z:b(x,y,z))
def col_a(): return columns('col_a',211,(4.4,3.2),10.5,1.35,(.05,.02),0,((-5.2,-4.0,-.8),(5.6,4.2,11.6)))
def col_b(): return columns('col_b',212,(3.8,3.4),2.6,1.15,(0,0),0,((-4.4,-4.0,-.7),(4.4,4.0,3.2)))
def fang(H,R,bend,x,y,z,c=(0,0),yaw=0.,k=1.2):
    t=np.clip(z/H,-.15,1.1); ox=c[0]+math.cos(yaw)*bend*H*t*np.abs(t); oy=c[1]+math.sin(yaw)*bend*H*t*np.abs(t); r=np.hypot(x-ox,y-oy); return (r-R*np.maximum(1-t,0)**(1/k)*(1+.16*np.exp(-((t-.02)/.05)**2)))*.93
def fang_a():
    """an ivory spike with a swollen foot"""
    def b(x,y,z): d=fang(5.4,.98,.16,x,y,z); d=smax(d,z-5.1,.05); a=np.arctan2(y,x); d=smin(d,ell(x,y,z,(0,0,.0),(1.25,1.2,.55)),.25); return d+.035*np.abs(np.sin(z*5.5+1.2*noise(x,y,z,.6,31)))+.05*np.abs(np.sin(a*4+z*.5))**3+pock(x,y,z,2.6,.06,33)*ss(1.6,.4,z)
    return solid('fang_a',221,b,(-1.6,-1.6,-.7),(2.3,1.6,5.4),((.9,.035,2.2),(.34,.015,1.6)),(1.5,.075,2.6))
def fang_b():
    """a clump of stumps"""
    L=[(0,0,2.6,.62,.10,0),(.95,.3,1.7,.5,.12,.6),(-.85,.5,2.0,.52,.1,2.4),(.2,-.95,1.4,.46,.14,4.6),(-.75,-.75,1.0,.42,.1,3.8),(1.0,-.7,.9,.38,.1,5.4),(.1,1.05,1.1,.42,.12,1.7)]
    def b(x,y,z):
        d=ell(x,y,z,(0,0,-.05),(1.75,1.65,.42))
        for cx,cy,H,R,be,yw in L: d=smin(d,fang(H,R,be,x,y,z,(cx,cy),yw),.14)
        return d+.030*np.abs(np.sin(z*7+1.2*noise(x,y,z,.8,41)))+pock(x,y,z,3.,.05,43)*ss(1.,.2,z)
    return solid('fang_b',222,b,(-2.0,-1.9,-.6),(2.0,1.9,2.9),((.7,.03,1.8),(.28,.012,1.4)),(1.1,.055,2.))
def horn():
    """a great curved pillar like a horn"""
    P=np.array([(0,0,-1),(-.6,0,2.5),(-.9,0,6),(-.2,0,9.6),(1.6,0,12.4),(4.2,0,14.0)],float)
    def b(x,y,z):
        d=None
        for i in range(5): e=rc(x,y,z,P[i],P[i+1],[1.75,1.45,1.25,.98,.62][i],[1.45,1.25,.98,.62,.10][i]); d=e if d is None else smin(d,e,.5)
        d=smin(d,ell(x,y,z,(0,0,-.3),(2.9,2.6,1.2)),1.0); a=np.arctan2(y,x); return d+.10*np.abs(np.sin(a*3.5+z*.25+.6*noise(x,y,z,.2,51)))**1.5+.10*np.abs(np.sin(z*1.9+noise(x,y,z,.4,52)))**3+.09*noise(x,y,z,.7,53)
    return solid('horn',231,b,(-3.4,-3,-1.6),(5.0,3,14.8),((2.2,.13,2.4),(.8,.06,2.),(.3,.02,1.)),(2.8,.14,2.8))
def hearth():
    """a bowl of black stone held by claws on three bent legs. Nobody has seen who sets them up"""
    def b(x,y,z):
        r=np.hypot(x,y); a=np.arctan2(y,x); w=.92*np.sqrt(np.clip((z-1.50)/.82,0,1.05))+.05; d=np.maximum(np.maximum(r-w,z-2.30)*.8,1.44-z); d=smax(d,-(ell(x,y,z,(0,0,2.50),(.80,.80,.62))),.04); d=smin(d,np.abs(np.hypot(r-.90,z-2.24))-.085,.05); d=smin(d,rc(x,y,z,(0,0,.9),(0,0,1.55),.10,.17),.1)
        for i in range(3):
            q=i*2*pi/3+.3; c,s=math.cos(q),math.sin(q); u,v=x*c+y*s,-x*s+y*c
            for p0,p1,ra,rb in(((.0,0,1.05),(.52,0,.98),.13,.10),((.52,0,.98),(.86,0,.42),.10,.085),((.86,0,.42),(1.16,0,.02),.085,.10),((.90,0,2.10),(1.17,0,2.50),.10,.07),((1.17,0,2.50),(1.02,0,3.02),.07,.012)): d=smin(d,rc(u,v,z,p0,p1,ra,rb),.05)
            for m in(-1,1): d=smin(d,rc(u,v,z,(1.10,0,.07),(1.40,m*.17,.01),.07,.02),.04)
        for i in range(3): q=i*2*pi/3+.3+pi/3; c,s=math.cos(q),math.sin(q); u,v=x*c+y*s,-x*s+y*c; d=smin(d,rc(u,v,z,(.90,0,2.18),(1.10,0,2.44),.07,.05),.04); d=smin(d,rc(u,v,z,(1.10,0,2.44),(1.02,0,2.74),.05,.01),.03)
        return d+.016*np.sin(a*24)*ss(1.5,1.7,z)*ss(2.25,2.0,z)*(r>.3)
    return solid('hearth',241,b,(-1.6,-1.6,-.12),(1.6,1.6,3.1),((.42,.022,1.),(.16,.010,1.)),(.9,.02,1.))
def cairn():
    L=[(0,0,.26,.62,.55,.30),(.05,.03,.74,.50,.46,.25),(-.04,.02,1.13,.40,.36,.20),(.03,-.02,1.45,.30,.27,.17),(0,.02,1.72,.20,.19,.13),(.01,0,1.92,.12,.12,.10)]
    def b(x,y,z):
        d=None
        for i,(cx,cy,cz,a,b_,c) in enumerate(L): e=ell(x,y,z,(cx,cy,cz),(a,b_,c))+.025*noise(x+i*7,y,z,1.9,61); d=e if d is None else np.minimum(d,e)
        for i in range(9): a=i*.7+.2; e=ell(x,y,z,(math.cos(a)*(.78+.12*math.sin(i*3)),math.sin(a)*(.78+.1*math.sin(i*5)),.08),(.17,.14,.11)); d=np.minimum(d,e)
        return d
    return solid('cairn',251,b,(-1.2,-1.2,-.2),(1.2,1.2,2.2),((.32,.014,1.),(.12,.006,1.)),(.7,.02,1.))
def star():
    """a ball of black spikes that hangs from a cord"""
    r=np.random.default_rng(26); V=unit(r.normal(size=(60,3))); S=[V[0]]
    for v in V[1:]:
        if len(S)<17 and min(np.linalg.norm(v-s) for s in S)>.62: S.append(v)
    def b(x,y,z):
        d=np.sqrt(x*x+y*y+z*z)-.42
        for i,v in enumerate(S): d=smin(d,rc(x,y,z,(0,0,0),tuple(v*(1.15+.45*math.sin(i*2.3)**2)),.17,.010),.09)
        return d
    return solid('star',261,b,(-1.8,-1.8,-1.8),(1.8,1.8,1.8),((.5,.02,1.),(.18,.008,1.)),(.8,.02,1.))
def shed():
    """half of an empty shell, lying on its back"""
    def b(x,y,z):
        X=(z-.30)*1.; d=skittle(y*1.0,x*0+(z-.52)*1.0,x+1.35,2.9,.66)
        inner=skittle(y,(z-.52),x+1.35,2.9,.60)+.02; d=smax(d,-inner,.02); d=smax(d,z-.72-.09*np.sin(x*4.1)-.06*np.sin(x*11+y*3)-.14*noise(x,y,0*z,1.6,71),.015); hole_=np.sqrt((x+.25)**2+(np.abs(y)-.50)**2+(z-.45)**2)-.15; return smax(d,-hole_,.02)+.008*np.abs(np.sin(x*17))
    return solid('shed',271,b,(-1.6,-1.0,-.25),(1.8,1.0,1.1),((.42,.012,1.),(.15,.006,1.)),(.55,.02,1.))
def boul_a(): return boul(281,1.6,'boul_a',.86)
def boul_b(): return boul(282,1.3,'boul_b',.62)
def egg_(seed,R,name,sq):
    """a stone the melt has rolled round"""
    def b(x,y,z): return ell(x,y,z,(0,0,R*sq*.62),(R*1.05,R*.92,R*sq))+.10*R*noise(x,y,z,.9/R,seed)+.03*R*noise(x,y,z,3./R,seed+1)
    return solid(name,seed,b,(-R*1.35,-R*1.35,-R*.6),(R*1.35,R*1.35,R*1.9),((R*.5,R*.025,1.),(R*.18,R*.010,1.)),(R*.8,R*.05,1.))
def round_a(): return egg_(291,1.4,'round_a',.86)
def round_b(): return egg_(292,1.0,'round_b',.70)
def slab_a(): r=C.slab_a(); r.n='slab_a'; return r
K=C.K={'pill_a':(pill_a,.055,(5200,1300,300,260),1024),'pill_b':(pill_b,.050,(4600,1200,280,240),1024),'pill_c':(pill_c,.070,(6400,1600,360,320),1024),'col_a':(col_a,.075,(7000,1900,420,340),1024),'col_b':(col_b,.050,(4200,1200,300,240),1024),'fang_a':(fang_a,.035,(2600,700,180,120),512),'fang_b':(fang_b,.032,(3400,900,220,160),512),'horn':(horn,.090,(5600,1500,340,280),1024),'hearth':(hearth,.022,(7600,2000,460,220),1024),'cairn':(cairn,.020,(3000,800,220,140),512),'star':(star,.026,(3400,900,240,80),512),'shed':(shed,.018,(4600,1200,300,160),1024),'boul_a':(boul_a,.030,(1500,420,110,80),512),'boul_b':(boul_b,.026,(1300,360,100,70),512),'round_a':(round_a,.030,(1300,340,90,70),512),'round_b':(round_b,.022,(1000,280,80,60),512),'slab_a':(slab_a,.12,(5200,1400,320,240),1024)}
SKIN=dict(pill_a=1.,pill_b=1.,pill_c=1.,fang_a=1.,fang_b=1.,shed=1.,hearth=.5,star=.5,horn=.25)
ATL=[('pill_a',0,0,1),('pill_b',1,0,1),('pill_c',2,0,1),('col_a',3,0,1),('col_b',0,1,1),('horn',1,1,1),('hearth',2,1,1),('shed',3,1,1),('slab_a',0,2,1),('fang_a',1,2,.5),('fang_b',1.5,2,.5),('cairn',1,2.5,.5),('star',1.5,2.5,.5),('boul_a',2,2,.5),('boul_b',2.5,2,.5),('round_a',2,2.5,.5),('round_b',2.5,2.5,.5)]
def cord(seed,q):
    """a rope of fibre with stones tied into it. Hangs down from nought"""
    r=np.random.default_rng(seed); L=r.uniform(5.5,8.5); n=[26,14,7][q]; k=[7,5,3][q]; V,T,A=[],[],[]; b=0; ph=r.uniform(0,6); cx=lambda t:.10*np.sin(t*5+ph)*t; cy=lambda t:.08*np.sin(t*4+ph*2)*t
    for s in range(3 if q==0 else 1):
        t=np.linspace(0,1,n); a=s*2.09+t*L*5; o=.030 if q==0 else 0; P=np.stack([cx(t)+np.cos(a)*o,cy(t)+np.sin(a)*o,-t*L],1); th=np.linspace(0,2*pi,k,endpoint=False); R=.030 if q==0 else .05; v=(P[:,None]+np.stack([np.cos(th)*R,np.sin(th)*R,0*th],1)[None]).reshape(-1,3); f=[]
        for i in range(n-1):
            for j in range(k): u,w=i*k+j,i*k+(j+1)%k; f+=[(u,u+k,w),(w,u+k,w+k)]
        V.append(v); T.append(np.array(f)+b); A.append(np.full(len(v),.05)); b+=len(v)
    for i in range(int(L*1.5)):
        t=(i+.6)/(L*1.5); R=r.uniform(.07,.20)*(1.25 if i%4==0 else 1); c=np.array([cx(t),cy(t),-t*L]); m,p=[(6,9),(4,6),(3,5)][q]; v=[c+[0,0,R*.8]]; 
        for a in range(1,m): 
            for e in range(p): an=e/p*2*pi+a*.3; rr=R*math.sin(a/m*pi)*r.uniform(.82,1.12); v.append(c+[math.cos(an)*rr,math.sin(an)*rr*.85,R*.8*math.cos(a/m*pi)])
        v.append(c-[0,0,R*.8]); f=[(0,1+e,1+(e+1)%p) for e in range(p)]
        for a in range(m-2):
            for e in range(p): u,w=1+a*p+e,1+a*p+(e+1)%p; f+=[(u,u+p,w),(w,u+p,w+p)]
        z=1+(m-2)*p; f+=[(z+e,len(v)-1,z+(e+1)%p) for e in range(p)]; V.append(np.array(v)); T.append(np.array(f)+b); A.append(np.full(len(v),1. if i%5==2 else r.uniform(.3,.7))); b+=len(v)
    return np.concatenate(V),np.concatenate(T),np.concatenate(A)
PLAIN={'lume_a':('VELUME',lambda q:blades(31,13,1.5,.24,.42,q)),'lume_b':('VELUME',lambda q:blades(35,9,.62,.11,.5,q)),'cord_a':('VECORD',lambda q:cord(3,q)),'cord_b':('VECORD',lambda q:cord(8,q)),'cord_c':('VECORD',lambda q:cord(14,q))}
def join():
    from PIL import Image
    kit.reset(); W,H=4096,3072; img=np.full((H,W,3),(128,128,140),np.uint8); tris=0
    for n,cx,cy,sz in ATL:
        f=f'{OUT}/{n}.npz'
        if not os.path.exists(f): print('missing',n); continue
        d=np.load(f); I=d['I']; N=int(sz*1024); assert I.shape[0]==N,(n,I.shape); x0,y0=int(cx*1024),int(cy*1024); img[y0:y0+N,x0:x0+N]=I
        for k in('_0','_1','_2','_c'):
            o=mesh(n+k,d['v'+k],d['t'+k]); me=o.data; tris+=len(d['t'+k])
            if k=='_c': me.materials.append(bpy.data.materials.get('C') or bpy.data.materials.new('C')); continue
            me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set(d['n'+k].tolist()); L=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); t=d['t'+k].ravel(); q=np.ones((len(t),4),F); q[:,0]=d['a'+k][t]; q[:,1]=ss(.35,.85,d['n'+k][:,2]); q[:,2]=SKIN.get(n,0.); L.data.foreach_set('color',q.ravel()); m=('VEBAKE' if k=='_0' else 'VEROCK'); me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
            if k=='_0': uv=d['uv'].copy(); uv[:,0]=(x0+uv[:,0]*N)/W; uv[:,1]=1-(y0+(1-uv[:,1])*N)/H; me.uv_layers.new(name='UVMap').data.foreach_set('uv',uv.astype(F).ravel())
    for n,(m,fn) in PLAIN.items():
        for q in(0,1,2): v,t,a=fn(q); flat(f'{n}_{q}',v,t,a,m); tris+=len(t)
        v,t,a=fn(2); o=mesh(n+'_c',v,t); o.data.materials.append(bpy.data.materials.get('C') or bpy.data.materials.new('C'))
    Image.fromarray(img).save(os.path.join(ROOT,'public/tex/ve_bake_n.webp'),quality=92,method=6); Image.fromarray(img).resize((W//2,H//2),Image.LANCZOS).save(os.path.join(ROOT,'public/tex/lo/ve_bake_n.webp'),quality=92,method=6)
    bpy.ops.export_scene.gltf(filepath=os.path.join(ROOT,'raw/verock.glb'),export_format='GLB',export_yup=True,export_apply=False,export_texcoords=True,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_materials='EXPORT',export_image_format='NONE'); print('kit',tris,'triangles',round(os.path.getsize(os.path.join(ROOT,'raw/verock.glb'))/1e6,1),'MB')
def look():
    """all of them side by side"""
    kit.reset(); x=0; sc=bpy.context.scene; objs=[]
    for i,(n,*_) in enumerate(ATL):
        f=f'{OUT}/{n}.npz'
        if not os.path.exists(f): continue
        d=np.load(f); v=d['v_0']; s=3.6/max(np.ptp(v[:,2]),np.ptp(v[:,0])*.8); o=mesh(n,v*s,d['t_0']); o.location=((i%6)*4.4-11,0,-(i//6)*4.6+4.6-min(0,(v[:,2]*s).min())*0); m=bpy.data.materials.new(n); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.55,.48,.38,1) if SKIN.get(n,0)==1 else (.10,.09,.09,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',np.zeros(len(o.data.polygons),bool))
    sc.render.engine='CYCLES'; sc.cycles.samples=24; w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.3,.25,1); sc.world=w; L=bpy.data.lights.new('s','SUN'); L.energy=4; l=bpy.data.objects.new('s',L); l.rotation_euler=(.9,.2,.6); sc.collection.objects.link(l); cd=bpy.data.cameras.new('c'); cd.type='ORTHO'; cd.ortho_scale=28; c=bpy.data.objects.new('c',cd); c.location=(0,-30,8); c.rotation_euler=(1.42,0,0); sc.collection.objects.link(c); sc.camera=c; sc.render.resolution_x,sc.render.resolution_y=1500,900; sc.render.image_settings.file_format='JPEG'; sc.render.filepath=os.environ['SCR']+'/vesper.jpg'; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    A=sys.argv[1:]
    if 'join' in A: join()
    elif 'look' in A: look()
    else:
        for n in [a for a in A if a in K] or list(K): make(n)
