"""The blankets on the bunks: real cloth. First it is let fall over the sleeper (BODY=json of their triangles in the axes of the bed, dumped from a browser), then it is taken by the hem and thrown to the wall, where it ends up in pleats.
The game plays that forwards when somebody gets up, and backwards when they draw it over themselves.
Written: public/anim/blanket.bin = columns along the bed, rows across, shapes; int16 positions in tenths of a millimetre (x along the bed, pillow at -x; y up; z to the aisle), then one byte of open sky for every corner of every shape"""
import sys,json,struct; from kit import *; from mathutils.bvhtree import BVHTree; reset(); T0=time.time(); sc=bpy.context.scene
NX,NY=int(os.environ.get('NX',82)),int(os.environ.get('NY',71)); EX,EY,NK=54,46,int(os.environ.get('NK',20)); X0,LX=-.555,1.62; WY,WW=.665,1.36; PL=5; top=.672
V_,F_=[],[]
for m in json.load(open(os.environ['BODY'])):
    v=np.array(m['V']).reshape(-1,3); i=np.array(m['I']); used,i=np.unique(i,return_inverse=True); v=v[used]; i=i.reshape(-1,3); b=len(V_); V_+=[(q[0],-q[2],q[1]) for q in v]; F_+=(i+b).tolist()
me=bpy.data.meshes.new('body'); me.from_pydata(V_,[],F_); me.update(); body=bpy.data.objects.new('body',me); sc.collection.objects.link(body)
md=body.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.013; md2=body.modifiers.new('s','SMOOTH'); md2.factor=.5; md2.iterations=4
dg=bpy.context.evaluated_depsgraph_get(); me2=bpy.data.meshes.new_from_object(body.evaluated_get(dg)); body.modifiers.clear(); body.data=me2; print('  LM body',len(me2.polygons),round(time.time()-T0,1),flush=True)
P=Part('bed'); P.box((-.05,.1,.60),(2.15,1.20,.138),'PLAIN_222222',.045,4); P.box((0,.1,.42),(2.3,1.35,.1),'PLAIN_222222',.02,2); P.box((0,.93,1.0),(2.6,.04,2.0),'PLAIN_222222',.0,1); P.box((0,-.02,.18),(2.24,1.08,.36),'PLAIN_222222',.0,1); bed=P.build()
for o,t in((body,.006),(bed,.005)): o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=t; o.collision.thickness_inner=.02; o.collision.cloth_friction=14; o.collision.damping=.5
xs=np.linspace(X0,X0+LX,NX); vs=np.linspace(0,1,NY); FLAT=np.array([(x,WY-v*WW,1.02 if v>0 else top+.02) for x in xs for v in vs],np.float32)
FLAT[:,2]=top+.02+.33*np.minimum(1,np.tile(vs,NX)/.10); fc=[(i*NY+j,i*NY+j+1,(i+1)*NY+j+1,(i+1)*NY+j) for i in range(NX-1) for j in range(NY-1)]
REST=np.array([(x,WY-v*WW,1.) for x in xs for v in vs],np.float32); J=np.tile(np.arange(NY),NX); I=np.repeat(np.arange(NX),NY)
def cloth(name,keys,pins,frames,ps):
    """keys: base shapes over time (first = start); pins: weight per corner"""
    m=bpy.data.meshes.new(name); m.from_pydata(keys[0].tolist(),[],fc); m.update(); o=bpy.data.objects.new(name,m); sc.collection.objects.link(o); o.shape_key_add(name='b',from_mix=False)
    for k,a in enumerate(keys[1:]): s=o.shape_key_add(name='k%d'%k,from_mix=False); s.data.foreach_set('co',a.astype(np.float32).ravel())
    r=o.shape_key_add(name='rest',from_mix=False); r.data.foreach_set('co',REST.ravel()); K=m.shape_keys; K.use_relative=False
    for b in K.key_blocks: b.interpolation='KEY_LINEAR'
    n=len(keys); f0,f1=K.key_blocks[0].frame,K.key_blocks[n-1].frame; K.eval_time=f0; K.keyframe_insert('eval_time',frame=1)
    if n>1: K.eval_time=f1; K.keyframe_insert('eval_time',frame=frames[0])
    ac=K.animation_data.action; cu=ac.fcurves if hasattr(ac,'fcurves') else ac.layers[0].strips[0].channelbags[0].fcurves
    for c in cu:
        for p in c.keyframe_points: p.interpolation='LINEAR'
    g=o.vertex_groups.new(name='pin'); [g.add([int(i)],float(w),'REPLACE') for i,w in enumerate(pins) if w>0]
    co=o.modifiers.new('cl','CLOTH'); q=co.settings; q.quality=10; q.mass=.30*LX*WW/(NX*NY)*0+.25; q.air_damping=2.2; q.tension_stiffness=22; q.compression_stiffness=14; q.shear_stiffness=7; q.bending_model='ANGULAR'; q.bending_stiffness=.9; q.bending_damping=.6; q.tension_damping=8; q.compression_damping=8; q.shear_damping=6; q.vertex_group_mass='pin'; q.pin_stiffness=ps; q.rest_shape_key=r
    c=co.collision_settings; c.collision_quality=4; c.distance_min=.006; c.use_self_collision=True; c.self_distance_min=.006; c.self_friction=6; co.point_cache.frame_start=1; co.point_cache.frame_end=frames[1]; sc.frame_start=1; sc.frame_end=frames[1]; OUT=[]
    for f in range(1,frames[1]+1):
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg).to_mesh(); a=np.empty(len(e.vertices)*3,np.float32); e.vertices.foreach_get('co',a); OUT.append(a.reshape(-1,3).copy())
        if f%12==0 or f==3: print('  LM',name,f,'z',OUT[-1][:,2].min().round(3),OUT[-1][:,2].max().round(3),'moved',round(float(np.linalg.norm(OUT[-1]-OUT[-2],axis=1).mean()*1000),2),'mm',round(time.time()-T0,1),flush=True)
    bpy.data.objects.remove(o); return OUT
# 1. it falls over the sleeper; the edge at the wall is tucked in
DROP=int(os.environ.get('DROP',56)); A=cloth('fall',[FLAT],np.where(J==0,1.,0.),(1,DROP),1.)[-1]
# 2. the hem goes over and to the wall, the rest after it, into pleats
rows=[round(j*(NY-1)/PL) for j in range(PL+1)]; W=np.zeros(NX*NY); W[J==0]=1.
for j,w in zip(rows[1:],(.55,.35,.35,.45,.9)): W[J==j]=w
MF=int(os.environ.get('MF',62)); SF=int(os.environ.get('SF',14)); N=30; win=((.32,.80),(.20,.84),(.10,.88),(.04,.93),(0.,1.)); arc=(.05,.15,.27,.36,.40); G=A.reshape(NX,NY,3); keys=[]
ss=lambda a,b,x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); rng=np.random.default_rng(5); wob=np.interp(np.arange(NX),np.linspace(0,NX-1,9),rng.uniform(-1,1,9))
for k in range(N+1):
    t=k/N; a=A.copy().reshape(NX,NY,3); late=.10*np.abs(xs+.33)/1.4
    for n,j in enumerate(rows[1:],1):
        s=G[:,j]; back=n%2==0; e=np.stack([s[:,0]*.985+.004*n,np.full(NX,.615 if back else .405)+.012*wob*(1 if back else -1)+.008*np.sin(xs*7+n),np.full(NX,top+.012+.021*n)],1); u=ss(win[n-1][0],win[n-1][1],t-late*(1-t))[:,None]; q=s+(e-s)*u; q[:,2]+=np.sin(np.pi*u[:,0])*arc[n-1]; a[:,j]=q
    keys.append(a.reshape(-1,3))
B=cloth('throw',keys,W,(MF,MF+SF),float(os.environ.get('PS',.9)))
# what the game gets
pick=[int(round(f)) for f in np.linspace(0,MF+SF-1,NK)][::-1]; gx=np.linspace(0,NX-1,EX); gy=np.linspace(0,NY-1,EY)
def thin(a):
    a=a.reshape(NX,NY,3); b=a.copy(); b[1:-1,1:-1]=.6*a[1:-1,1:-1]+.1*(a[2:,1:-1]+a[:-2,1:-1]+a[1:-1,2:]+a[1:-1,:-2]); i=np.minimum(gx.astype(int),NX-2); j=np.minimum(gy.astype(int),NY-2); u=(gx-i)[:,None,None]; v=(gy-j)[None,:,None]; return (b[i][:,j]*(1-u)+b[i+1][:,j]*u)*(1-v)+(b[i][:,j+1]*(1-u)+b[i+1][:,j+1]*u)*v
K=[thin(B[f]) for f in pick]; tri=[(i*EY+j,i*EY+j+1,(i+1)*EY+j+1,(i+1)*EY+j) for i in range(EX-1) for j in range(EY-1)]
fixed=[BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()) for o in(body,bed)]; rs=[]; ga=pi*(3-5**.5)
for i in range(26): z=1-(i+.5)/26; r=(1-z*z)**.5; rs.append((r*cos(ga*i),r*sin(ga*i),z)) if False else rs.append((r*math.cos(ga*i),r*math.sin(ga*i),z))
SKY=[]
for a in K:
    p=a.reshape(-1,3); own=BVHTree.FromPolygons(p.tolist(),tri); g=a; du=np.gradient(g,axis=0); dv=np.gradient(g,axis=1); n=np.cross(dv,du).reshape(-1,3); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; out=np.empty(len(p))
    for i in range(len(p)):
        o=V(p[i]); nn=V(n[i]); q=nn.to_track_quat('Z','Y'); s=0.
        for d in rs:
            w=q@V(d); h=.45; st=o+nn*.012
            for tr in(own,*fixed):
                c=tr.ray_cast(st,w,h)[3]
                if c is not None: h=c
            s+=1-max(0,1-h/.45)**1.2*.95
        out[i]=s/len(rs)
    SKY.append(out)
print('  LM open sky',round(time.time()-T0,1)); Q=np.stack([np.stack([a.reshape(-1,3)[:,0],a.reshape(-1,3)[:,2],-a.reshape(-1,3)[:,1]],1) for a in K])
d_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../public/anim'); f=d_+'/blanket.bin'; open(f,'wb').write(struct.pack('<3H',EX,EY,NK)+np.round(Q*10000).astype('<i2').tobytes()+np.round(np.clip(np.stack(SKY),0,1)*255).astype('u1').tobytes()); print('  LM blanket',pick,os.path.getsize(f)//1000,'kB',round(time.time()-T0,1))
if arg('shot'):
    body.data.materials.clear(); body.data.materials.append(mat('PLAIN_4a6070_.8_0'))
    for k in(NK-1,NK*2//3,NK//3,0):
        mm=bpy.data.meshes.new('x'); mm.from_pydata(K[k].reshape(-1,3).tolist(),[],tri); [setattr(p_,'use_smooth',True) for p_ in mm.polygons]; mm.materials.append(mat('PLAIN_8a4a30_.9_0')); o=bpy.data.objects.new('x%d'%k,mm); sc.collection.objects.link(o); render(SCR+f'/bl{k}.jpg',(.3,-2.3,1.75),(.1,.05,.70),34,(800,450),10,sun=(.4,-.9,.9),sun_e=2.2,sky_e=.45); bpy.data.objects.remove(o)
