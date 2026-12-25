"""third part of pod.py: comparison pictures, baked light, export"""
SLIDE=float(os.environ.get('SLIDE',0)); LIDS=[OB[k] for k in OB if k in('LID','LIDX','LIDIN','NIGHT') or k[:3] in('ROT','PAD')]
def slide(d):
    for o in LIDS: o.location.x=o.get('x0',o.location.x)-d if 'x0' in o else (o.__setitem__('x0',o.location.x),o.location.x-d)[1]
def bar(d): o=OB['BAR']; o.location.x=d
OB['COL_pod'].hide_render=True
for k in range(1,6): OB[f'LCD{k}'].hide_render=True
if bpy.context.scene.world is None: bpy.context.scene.world=bpy.data.worlds.new('w')
if os.environ.get('VIEW'): # any look at it: camera and target in units, separated by semicolons
    sc=bpy.context.scene
    for i_,q_ in enumerate(os.environ['VIEW'].split(';')):
        v_=[float(t) for t in q_.split(',')]; slide(v_[7] if len(v_)>7 else SLIDE); bar((v_[8] if len(v_)>8 else -1.62)*K); sc.world.use_nodes=True; bg=sc.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.93,.96,1,1); bg.inputs[1].default_value=.55; L_=light((v_[0]*K,v_[1]*K*.5,3.2),160,(1,.98,.95),1.6); L_.rotation_euler=(V((0,0,.3))-L_.location).to_track_quat('-Z','Y').to_euler()
        render(f'{SCR}/view{os.environ.get("TAG","")}{i_}.jpg',(v_[0]*K,v_[1]*K,(v_[2]+Z0)*K),(v_[3]*K,v_[4]*K,(v_[5]+Z0)*K),v_[6],(900,600),int(os.environ.get('SPP',24)),(0,0,1),0,(.93,.96,1),.55,0); bpy.data.objects.remove(L_)
    sys.stdout.flush(); os._exit(0)
if arg('cmp'): # the same two cameras that took the photographs
    import json; J=json.load(open(os.environ['FIT'])); v=np.array(J['v']); n=len(J['d']); sc=bpy.context.scene
    from scipy.spatial.transform import Rotation as Ro
    for kk,(ph,res,cen) in enumerate(((1,(1000,572),(500,286)),(4,(1000,567),(500,283)))):
        if not arg('c%d'%ph): continue
        c=v[n+9*kk:n+9*kk+9]; Rm=Ro.from_rotvec(c[:3]).as_matrix(); t=np.array([c[3],c[4],np.exp(c[5])]); fpx=np.exp(c[6])*1000; pos=-Rm.T@t; X=M(((*Rm[0],0),(*(-Rm[1]),0),(*(-Rm[2]),0),(0,0,0,1))).transposed(); X.translation=V((pos[0]*K,pos[1]*K,(pos[2]+Z0)*K))
        cd=bpy.data.cameras.new('c'); co_=bpy.data.objects.new('c',cd); sc.collection.objects.link(co_); co_.matrix_world=X; cd.sensor_width=36; cd.lens=fpx/res[0]*36; ox,oy=cen[0]+c[7]*1000,cen[1]+c[8]*1000; cd.shift_x=-(ox-res[0]/2)/res[0]; cd.shift_y=(oy-res[1]/2)/res[0]; cd.clip_start=.05; sc.camera=co_
        slide(1.508*K if ph==4 else 0); bar(-1.62*K); OB['CASE'].hide_render=False; [setattr(OB[q_],'hide_render',True) for q_ in('LCD0',)]
        sc.world.use_nodes=True; bg=sc.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.93,.96,1,1); bg.inputs[1].default_value=.62; L_=light((pos[0]*K*.4,pos[1]*K*1.3,4.2),330,(1,.98,.95),2.4); L_.rotation_euler=(V((0,0,.3))-L_.location).to_track_quat('-Z','Y').to_euler()
        z_=float(os.environ.get('ZOOM',1.5)); sc.render.resolution_x,sc.render.resolution_y=res; sc.render.resolution_percentage=int(100*z_); sc.cycles.samples=int(os.environ.get('SPP',48)); sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=0; sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=f'{SCR}/pod_c{ph}.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(L_); print('RENDER',ph,flush=True)
    sys.stdout.flush(); os._exit(0)

# ================================================================== the light it stands in: a piece of the cryo room round it (room: s along the ring = -y here, y across = x+1.826)
YR=1.826; ROOM=[]
def slab(c,d,h_): p=Part('RM%d'%len(ROOM)); p.box(c,d,'PLAIN_'+h_+'_.8',0); o=p.build(); ROOM.append(o); return o
HWR,CHR=3.35,3.55; xm=-YR; XW=HWR-YR; XE=-HWR-YR
slab((xm,0,-.05),(2*HWR,16,.1),'b9b8b0'); slab((xm,0,CHR+.05),(2.2,16,.1),'cfc8b6'); slab((XW+.05,0,1.2),(.1,16,2.5),'a9aaa2'); slab((XE-.05,0,1.2),(.1,16,2.5),'d8d4c8')
for q in(-1,1): o=slab((xm+q*(HWR-.375),0,2.78),(1.14,16,.08),'d2cdbf'); o.rotation_euler=(0,q*.85,0); o=slab((xm+q*(HWR-1.5),0,3.375),(1.6,16,.08),'cfc8b6'); o.rotation_euler=(0,q*.225,0); slab((xm,q*7,1.7),(2*HWR,.1,3.6),'a7a18d')
for i in range(-2,3): # dais, kerbs, the neighbours
    y0=i*2.2
    if i: b_=slab((0,y0,.55),(2.7,1.22,.75),'c9c7be')
    slab((.62,y0+1.1,.04),(1.9+.02,.76,.08),'c6c6c0'); [slab((.62,y0+q*.775,.10),(1.9,.11,.20),'d2d2cc') for q in(-1,1)]
slab((-1.50,0,.10),(.13,12,.20),'d2d2cc')
for q in(-1,1): light((xm+q*1.55,0,CHR-.2),5.6*10,(1,.93,.82),.2,'AREA',(0,0,0),10)
INN=[OB[k] for k in('INNER','BAR','LIDIN')]; VX=[OB[k] for k in OB if k in('HULLX','CASE','KNOB','LIDX','VALVE') or k[:3] in('ROT','PAD')]; ARCH=[OB['HULL'],OB['LID']]; LQ=[OB[k] for k in OB if k[:3]=='LCD']; [setattr(o,'hide_render',True) for o in LQ]; OB['NIGHT'].hide_render=True
def fine(o,L): # long faces get corners in between, so that light painted at corners can follow the shade
    bm=bmesh.new(); bm.from_mesh(o.data)
    for _ in range(5):
        E=[e for e in bm.edges if e.calc_length()>L and any(2*f.calc_area()/e.calc_length()>.035 for f in e.link_faces)]
        if not E: break
        bmesh.ops.subdivide_edges(bm,edges=E,cuts=1,use_grid_fill=False); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
    bm.to_mesh(o.data); bm.free()
fine(OB['INNER'],.16); fine(OB['LIDIN'],.20); fine(OB['LIDX'],.25)
slide(0); bar(-1.62*K); V_=int(os.environ.get('VSPP',48)); N_S=int(os.environ.get('SPPB',72))
bake_lit(ARCH,VX,'pod',1024,(('lamp',0.,True),),samples=N_S,vsamples=V_,also=ROOM+INN,own=True)
slide(1.35); bake_lit([OB['HULL']],[],'podopen',1024,(('lamp',0.,True),),samples=N_S,vsamples=V_,also=ROOM+INN+VX+[OB['LID']],own=True); OB['HULL']['lm']='pod'
a,b=[np.asarray(Image.open(f'{LM}/{n_}_lamp.webp')) for n_ in('pod','podopen')]; Image.fromarray(np.maximum(a,b)).save(LM+'/pod_lamp.webp',quality=90,method=6); os.remove(LM+'/podopen_lamp.webp'); Image.fromarray(np.zeros((8,8,3),np.uint8)).save(LM+'/pod_day.webp')
[bpy.data.objects.remove(o) for o in ROOM]; bpy.context.view_layer.update()
OB['COL_pod'].hide_render=True # the bake above shows everything again that it had hidden, and this box would shade the whole inside
OB['BAR'].hide_render=True; bake_ao([OB['INNER']],32,.55); OB['BAR'].hide_render=False; bar(.98*K); bake_ao([OB['BAR']],32,.40); bar(-1.62*K); slide(0); OB['INNER'].hide_render=OB['BAR'].hide_render=True; bake_ao([OB['LIDIN']],32,.45) # the bar where one sees it: at the head end; say('lit',os.path.getsize(LM+'/pod_lamp.webp')//1000,'kB')
for o in OB.values(): o.hide_render=False; o['pod']=1
for o in LIDS:
    if o is not OB['LID']: 
        X=o.matrix_world.copy(); o.parent=OB['LID']; o.matrix_world=X
for k in list(OB['LID'].keys()):
    if k=='x0': del OB['LID'][k]
export('pod')
