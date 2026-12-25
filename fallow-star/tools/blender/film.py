"""The film that is drawn over the sleeper: real cloth, solved over the body as the game poses it (BODY=json of its triangles, dumped from a browser).
Written: public/anim/film.bin = rows, columns, frames, then int16 positions in tenths of a millimetre, pod axes (x head, y left, z up from the floor)"""
import sys,json,struct; from kit import *; reset(); K=.61; Z0=.143; T0=time.time()
U=lambda x,y,z:(x*K,y*K,(z+Z0)*K); TAG=os.environ.get('TAG',''); NX,NY=int(os.environ.get('NX',104)),int(os.environ.get('NY',48)); BX,BY=-.81,.484; X0,X1,YE=-1.655,.93,.505; sc=bpy.context.scene
V_,F_=[],[]
for m in json.load(open(os.environ['BODY'])):
    v=np.array(m['V']).reshape(-1,3); i=np.array(m['I']).reshape(-1,3); i=i[(v[i][:,:,1].max(1)<1.50)]; b=len(V_); V_+=[(BX+q[1],q[0],BY-q[2]) for q in v]; F_+=(i+b).tolist()
me=bpy.data.meshes.new('body'); me.from_pydata(V_,[],F_); me.update(); body=bpy.data.objects.new('body',me); sc.collection.objects.link(body)
bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(me); bm.free()
md=body.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.011; md2=body.modifiers.new('s','SMOOTH'); md2.factor=.5; md2.iterations=2
dg=bpy.context.evaluated_depsgraph_get(); me2=bpy.data.meshes.new_from_object(body.evaluated_get(dg)); body.modifiers.clear(); body.data=me2; print('body',len(me2.polygons))
# what else it can lie on: sling, rails, floor of the well
P=Part('bed'); P.grid(lambda u,v:U(-1.70+3.3*u,(v*2-1)*.47,.478-.050*(1-(v*2-1)**2)**.8),30,12,'PLAIN_222222',smooth=True); [P.box(U(-.235,s*.48,.722),(2.93*K,.066*K,.026*K),'PLAIN_222222',.004,1) for s in(-1,1)]; bed=P.build()
for o,t in((body,.004),(bed,.004)): c=o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=t; o.collision.thickness_inner=.02; o.collision.cloth_friction=8; o.collision.damping=.6
# the sheet: laid from foot to chest, a little more of it than needed
rng=np.random.default_rng(3); xs=np.linspace(X0,X1,NX); ys=np.linspace(-YE,YE,NY); pts=[]
for i,x in enumerate(xs):
    for j,y in enumerate(ys):
        k=abs(y)/YE; f=(x-X0)/(X1-X0); rise=.742+(.920-.742)*max(0,1-((1-f)/.10))**1.0*(1-k**6); z=rise+.035*(1-k**4)*(1-math.exp(-f*9)); z=max(z,.742); pts.append(U(x,y,z+.0))
fc=[(i*NY+j,(i+1)*NY+j,(i+1)*NY+j+1,i*NY+j+1) for i in range(NX-1) for j in range(NY-1)]; fm=bpy.data.meshes.new('film'); fm.from_pydata(pts,[],fc); fm.update(); film=bpy.data.objects.new('film',fm); sc.collection.objects.link(film)
g=film.vertex_groups.new(name='pin'); g.add([i*NY+j for i in range(NX) for j in range(NY) if j in(0,NY-1) or i==0 or i==NX-1],1,'REPLACE')
co=film.modifiers.new('cl','CLOTH'); q=co.settings; q.quality=12; q.mass=.045; q.air_damping=1.5; q.tension_stiffness=30; q.compression_stiffness=6; q.shear_stiffness=4; q.bending_model='ANGULAR'; q.bending_stiffness=.03; q.bending_damping=.08; q.tension_damping=8; q.compression_damping=4; q.shear_damping=4; q.vertex_group_mass='pin'; q.shrink_min=q.shrink_max=float(os.environ.get('SL',-.082)); q.pin_stiffness=5
co.collision_settings.collision_quality=4; co.collision_settings.distance_min=.003; co.collision_settings.use_self_collision=False
FR=int(os.environ.get('FR',50)); DR=int(os.environ.get('DR',24)); co.point_cache.frame_start=1; co.point_cache.frame_end=FR; sc.frame_start=1; sc.frame_end=FR
q.use_pressure=True; q.uniform_pressure_force=0; q.keyframe_insert('uniform_pressure_force',frame=DR); q.uniform_pressure_force=float(os.environ.get('PR',-15)); q.keyframe_insert('uniform_pressure_force',frame=DR+12)
OUT=[]; 
for f in range(1,FR+1):
    sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); m=film.evaluated_get(dg).to_mesh(); a=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',a); OUT.append(a.reshape(-1,3).copy())
    if f%8==0: a=OUT[-1]; print('  LM frame',f,'z',a[:,2].min().round(3),a[:,2].max().round(3),'moved',float(np.linalg.norm(OUT[-1]-OUT[-2],axis=1).mean()*1000).__round__(2),'mm',round(time.time()-T0,1),flush=True)
OUT=np.array(OUT); np.save(os.environ.get('SCR','.')+f'/film{TAG}.npy',OUT); bpy.ops.wm.save_as_mainfile(filepath=os.environ.get('SCR','.')+f'/film{TAG}.blend')
# what the game gets: the sheet as it lies, then as the air is drawn from under it; the saw teeth of the solver smoothed away
def smo(a,k=2):
    a=a.reshape(NX,NY,3).copy()
    for _ in range(k): b=a.copy(); b[1:-1,1:-1]=.40*a[1:-1,1:-1]+.15*(a[2:,1:-1]+a[:-2,1:-1]+a[1:-1,2:]+a[1:-1,:-2]); a=b
    return a
KEY=[DR]+[DR+int(round((FR-DR)*t)) for t in(.17,.32,.48,.68,1.)]; SM=[smo(OUT[f-1]) for f in KEY]
if not TAG:
    d_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../public/anim'); os.makedirs(d_,exist_ok=True); open(d_+'/film.bin','wb').write(struct.pack('<3H',NX,NY,len(KEY))+np.round(np.stack(SM)*10000).astype('<i2').tobytes()); print('  LM film',KEY,os.path.getsize(d_+'/film.bin')//1000,'kB')
OUT[DR-1]=SM[0].reshape(-1,3); OUT[FR-1]=SM[-1].reshape(-1,3)
if arg('shot'):
    for m in film.modifiers: pass
    for k,(f,cam,look,le) in enumerate(((DR,(-.3,1.5,1.55),(-.2,0,.45),38),(FR,(-.3,1.5,1.55),(-.2,0,.45),38),(FR,(-.55,-.55,1.25),(.45,.0,.55),36))):
        a=OUT[f-1]; mm=bpy.data.meshes.new('x'); mm.from_pydata(a.tolist(),[],fc); [setattr(p_,'use_smooth',True) for p_ in mm.polygons]; mm.materials.append(mat('PLAIN_b8bcc0_.22_0')); o=bpy.data.objects.new('x%d'%k,mm); sc.collection.objects.link(o); film.hide_render=True; render(SCR+f'/film{TAG}{k}.jpg',cam,look,le,(900,520),12,sun=(.4,-.9,.6),sun_e=2.2,sky_e=.35); bpy.data.objects.remove(o)
