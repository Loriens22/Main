"""second half of pod.py: scale, atlas, paint (worn enamel worked out from edges, corners, dirt and use), light, export"""
from scipy.spatial import cKDTree; from scipy import ndimage as ndi; from PIL import Image; from sculpt import noise as nz
F32=np.float32; SIZE=int(os.environ.get('ATLAS',3072)); T0=time.time(); say=lambda *a:print('  LM',*a,round(time.time()-T0,1),'s',flush=True)
GRP=dict(HULL=H,HULLX=HX,INNER=D,CASE=C,KNOB=N_,LID=LD,LIDX=LX_,LIDIN=LI,NIGHT=NT,BAR=B,VALVE=VA,COL_pod=CO); OB={}
for i,p in enumerate(ROT): GRP[f'ROT{i}']=p
for i,p in enumerate(PADS): GRP[f'PAD{i}']=p
for i,p in enumerate(LCDS): GRP[f'LCD{i}']=p
for k,p in GRP.items(): OB[k]=p.build(34)
for k,o in OB.items(): # units to metres, feet on the ground; cloth and metal keep their true grain
    o.location=((o.location.x)*K,(o.location.y)*K,(o.location.z+Z0)*K if k not in('x',) else 0); me=o.data; me.transform(M.Scale(K,4)); me.update()
    if me.uv_layers:
        fit=np.array([m.name.startswith(('pod@','SCR')) for m in me.materials]+[False]); mi=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('material_index',mi); n=len(me.loops); u=np.empty(n*2,F32); me.uv_layers[0].data.foreach_get('uv',u); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); keep=np.repeat(fit[mi],lt); u=u.reshape(-1,2); u[~keep]*=K; me.uv_layers[0].data.foreach_set('uv',u.ravel())
orient_all()
def chop(o,planes,drop=None): # long rings are cut where nobody notices, so that they lie close together on the sheet
    bm=bmesh.new(); bm.from_mesh(o.data)
    if drop: bmesh.ops.delete(bm,geom=[f for f in bm.faces if drop(f)],context='FACES')
    for ax,v in planes:
        n_=V((0,0,0)); n_[ax]=1; c_=n_*(v*K-o.location[ax]); r_=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=c_,plane_no=n_,dist=1e-5); ee=[e for e in r_['geom_cut'] if isinstance(e,bmesh.types.BMEdge) and len(e.link_faces)==2 and e.calc_face_angle(1)<.02 or 0]; bmesh.ops.split_edges(bm,edges=[e for e in ee if e.is_valid])
    bm.to_mesh(o.data); bm.free()
hz=lambda v:v/K-Z0
chop(OB['HULL'],[(0,-1.66),(0,-.75),(0,.36),(0,1.80),(1,-.495),(1,.495)],lambda f:f.normal.z<-.9 and max(hz(v.co.z+OB['HULL'].location.z) for v in f.verts)<.02 or f.normal.z>.9 and max(hz(v.co.z+OB['HULL'].location.z) for v in f.verts)<.12)
chop(OB['LID'],[],lambda f:f.normal.z<-.7 and min(hz(v.co.z+OB['LID'].location.z) for v in f.verts)>.925 and max((v.co.x+OB['LID'].location.x)/K for v in f.verts)<1.79 and min((v.co.x+OB['LID'].location.x)/K for v in f.verts)>-2.1)
for k,o in OB.items():
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm,faces=bm.faces[:],quad_method='BEAUTY',ngon_method='BEAUTY'); bm.to_mesh(o.data); bm.free()
QUICK=arg('quick')
if QUICK: exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'podlight.py')).read())
say('built',sum(len(o.data.polygons) for k,o in OB.items() if k!='COL_pod'),'tris',{k:len(o.data.polygons) for k,o in OB.items() if len(o.data.polygons)>300})
# ---- what nobody can ever see, shut or open, needs no paint and no triangles
from mathutils.bvhtree import BVHTree
MOVE=[k for k in OB if k in('LID','LIDX','LIDIN','NIGHT') or k[:3] in('ROT','PAD')]
def world(dl,db):
    V_,T_,k0=[],[],0
    for k,o in OB.items():
        if k=='COL_pod' or k[:3]=='LCD': continue
        off=V((-dl if k in MOVE else 0,0,0)) if k!='BAR' else V((db,0,0)); X=M.Translation(off)@M.Translation(o.location)@o.rotation_euler.to_matrix().to_4x4(); vs=[tuple(X@v.co) for v in o.data.vertices]; V_+=vs; T_+=[tuple(i+k0 for i in f.vertices) for f in o.data.polygons]; k0+=len(vs)
    return BVHTree.FromPolygons(V_,T_,all_triangles=True)
CF=[(0,0),(1.40,-1.0),(.7,.6)]; BV=[world(*c) for c in CF]; dirs=[(math.cos(i*2.39996)*math.sqrt(1-((i+.5)/48)**2),math.sin(i*2.39996)*math.sqrt(1-((i+.5)/48)**2),(i+.5)/48) for i in range(48)]; gone={}
for k,o in OB.items():
    if k in('COL_pod','NIGHT') or k[:3] in('LCD','ROT','PAD'): continue
    X=M.Translation(o.location)@o.rotation_euler.to_matrix().to_4x4(); me=o.data; bad=[]; painted=[bool(q) and q.name.startswith('pod@') for q in me.materials]
    for f in me.polygons:
        if not painted[f.material_index] and k in('CASE','VALVE','HULLX','LIDX','BAR'): continue
        n=(X.to_3x3()@f.normal).normalized(); Q=n.to_track_quat('Z','Y').to_matrix(); vs=[X@me.vertices[i].co for i in f.vertices]; c=sum(vs,V())/3; seen=False
        for pt in [c]+[c.lerp(v,.85) for v in vs]:
            for (dl,db),bv in zip(CF,BV):
                off=V((-dl if k in MOVE else db if k=='BAR' else 0,0,0)); far=0
                for d in dirs:
                    h=bv.ray_cast(pt+off+n*.0008,Q@V(d),.3)[3]; far+=h is None or h>.16
                    if far>0: seen=True; break
                if seen: break
            if seen: break
        if not seen: bad.append(f.index)
    if bad: gone[k]=len(bad); bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in bad],context='FACES'); bm.to_mesh(me); bm.free()
say('hidden faces dropped',gone,'left',sum(len(o.data.polygons) for k,o in OB.items() if k!='COL_pod'))
# ---- atlas for everything that is painted
PO_=[o for k,o in OB.items() if k!='COL_pod' and any(m and m.name.startswith('pod@') and m.name[4]!='l' for m in o.data.materials)]
def pick(lab): 
    for o in PO_:
        me=o.data; ok=np.array([m.name.startswith('pod@') and (m.name[4]=='l')==lab for m in me.materials]); mi=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('material_index',mi); me.polygons.foreach_set('select',ok[mi])
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in PO_]; bpy.context.view_layer.objects.active=PO_[0]
bpy.ops.object.mode_set(mode='EDIT'); bpy.context.scene.tool_settings.mesh_select_mode=(False,False,True); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT'); pick(False); bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.uv.smart_project(angle_limit=rad(50),island_margin=0,area_weight=0,correct_aspect=False,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); LAB=.945
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; from scipy.spatial import ConvexHull
def skyline(wh,W): # lowest place first, widest gap kept; returns positions and the height used
    sky=[[0,0,W]]; pos=[None]*len(wh); top=0
    for i in sorted(range(len(wh)),key=lambda i:(-wh[i][1],-wh[i][0])):
        w,h=wh[i]; best=None
        for a in range(len(sky)):
            x_=sky[a][0]
            if x_+w>W: break
            y_=0; b=a; left=w
            while left>0: y_=max(y_,sky[b][1]); left-=sky[b][2]; b+=1
            if best is None or y_<best[0]: best=(y_,x_,a)
        if best is None: return None,9e9
        y_,x_,a=best; pos[i]=(x_,y_); top=max(top,y_+h); new=[x_,y_+h,w]; rest=[]
        for t in sky[a:]:
            e=t[0]+t[2]; 
            if e<=x_+w: continue
            if t[0]<x_+w: t=[x_+w,t[1],e-x_-w]
            rest.append(t)
        sky=sky[:a]+[new]+rest; m_=[sky[0]]
        for t in sky[1:]:
            if t[1]==m_[-1][1]: m_[-1][2]+=t[2]
            else: m_.append(t)
        sky=m_
    return pos,top
def pack(objs,R_,LAB_,mg=3):
    IS=[]; DAT=[]
    for o in objs: # texels go where eyes go: undersides, insides and plates get fewer; judged piece by piece
        me=o.data; n=len(me.polygons); mi=np.empty(n,np.int32); me.polygons.foreach_get('material_index',mi); kd_=np.array([m.name[4:] if m.name.startswith('pod@') else '' for m in me.materials])[mi]; uv=np.empty(n*6,F32); me.uv_layers[0].data.foreach_get('uv',uv); vi=np.empty(n*3,np.int32); me.loops.foreach_get('vertex_index',vi); nz_=np.empty(n*3,F32); me.polygons.foreach_get('normal',nz_); ar=np.empty(n,F32); me.polygons.foreach_get('area',ar); nz_=nz_.reshape(-1,3)[:,2]; sel=np.isin(kd_,list('wpcrq'))
        ky=np.unique(np.c_[vi,np.round(uv.reshape(-1,2)*20000).astype(np.int64)],axis=0,return_inverse=True)[1].ravel(); fc=np.repeat(np.arange(n),3); k_=ky.max()+1; cc=connected_components(coo_matrix((np.ones(3*n),(fc,n+ky)),shape=(n+k_,n+k_)),directed=False)[1][:n]
        w_=np.where(nz_<-.7,.25,1.)*np.where(np.isin(kd_,['p','c']),.75,1.)*(.55 if o.name in('INNER','LIDIN') else 1.); uv=uv.reshape(n,3,2).astype(np.float64); DAT.append((me,uv)); e1_,e2_=uv[:,1]-uv[:,0],uv[:,2]-uv[:,0]; au=np.abs(e1_[:,0]*e2_[:,1]-e1_[:,1]*e2_[:,0])/2; order=np.argsort(cc,kind='stable'); cs=cc[order]; cutp=np.flatnonzero(np.r_[True,cs[1:]!=cs[:-1],True])
        for a_,b_ in zip(cutp[:-1],cutp[1:]):
            q_=order[a_:b_]
            if not sel[q_[0]]: continue
            sc_=math.sqrt(ar[q_].sum()/max(au[q_].sum(),1e-14))*float((ar[q_]*w_[q_]).sum()/max(ar[q_].sum(),1e-14)); P_=uv[q_].reshape(-1,2)*sc_
            try: hl=P_[ConvexHull(P_).vertices]
            except Exception: hl=P_
            best=None
            for g in np.unique(np.round(np.arctan2(*(np.roll(hl,-1,0)-hl).T[::-1])%(math.pi/2),4)): c_,s_=math.cos(g),math.sin(g); Q_=hl@np.array(((c_,-s_),(s_,c_))); d_=Q_.max(0)-Q_.min(0); best=min(best or (9e9,),(d_[0]*d_[1]+1e-4*d_.sum(),g))
            g=best[1]; c_,s_=math.cos(g),math.sin(g); Q_=P_@np.array(((c_,-s_),(s_,c_))); 
            if np.ptp(Q_[:,1])>np.ptp(Q_[:,0]): Q_=Q_[:,::-1]*(1,-1)
            Q_=Q_-Q_.min(0); IS.append((len(DAT)-1,q_,Q_,Q_.max(0)))
    H_=int(R_*LAB_); lo_,hi_=100.,4000.
    for _ in range(18):
        t=(lo_+hi_)/2; ps,top=skyline([(int(math.ceil(d[0]*t))+2*mg,int(math.ceil(d[1]*t))+2*mg) for *_,d in IS],R_); 
        if top<=H_: lo_=t; keep=ps
        else: hi_=t
    for (o_,q_,Q_,d),(px,py) in zip(IS,keep): DAT[o_][1][q_]=((Q_*lo_+(px+mg,py+mg))/(R_,H_)).reshape(-1,3,2)
    for me,uv in DAT: me.uv_layers[0].data.foreach_set('uv',uv.astype(F32).ravel())
    say('packed',len(IS),'pieces,',round(1000/lo_,2),'mm per texel')
pack(PO_,SIZE,LAB)
LAB=.945; TRI=[]; EDG=[]
for o in PO_:
    me=o.data; n=len(me.polygons); mi=np.empty(n,np.int32); me.polygons.foreach_get('material_index',mi); kind=np.array([m.name[4:] if m.name.startswith('pod@') else '' for m in me.materials]); uv=np.empty(len(me.loops)*2,F32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2); kf=kind[mi]
    pt=np.isin(kf,list('wpcrq')); uv[pt]*=(1,LAB)
    for i in range(4): q=kf==f'l{i}'; uv[q]=uv[q]*(.246,1-LAB-.004)+(i*.25+.002,LAB+.002)
    me.uv_layers[0].data.foreach_set('uv',uv.ravel()); vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); vi=vi.reshape(-1,3); co=np.empty(len(me.vertices)*3,F32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)@np.array(o.matrix_world,F32)[:3,:3].T+np.array(o.matrix_world,F32)[:3,3]
    P=co[vi]; fn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12); TRI.append((P[pt],uv[pt].copy(),fn[pt],kf[pt],np.full(pt.sum(),o.name)))
    bm=bmesh.new(); bm.from_mesh(me); X=o.matrix_world # outer corners, where paint goes first
    for e in bm.edges:
        if len(e.link_faces)==2 and e.is_convex and pt[e.link_faces[0].index] and pt[e.link_faces[1].index] and e.calc_face_angle(0)>rad(17):
            a,b=X@e.verts[0].co,X@e.verts[1].co; m_=max(2,int((b-a).length/.004)); EDG+= [tuple(a.lerp(b,i/m_)) for i in range(m_+1)]
    bm.free()
P=np.concatenate([t[0] for t in TRI]).astype(np.float64); uvT=np.concatenate([t[1] for t in TRI]).astype(np.float64); fnT=np.concatenate([t[2] for t in TRI]); kT=np.concatenate([t[3] for t in TRI]); oT=np.concatenate([t[4] for t in TRI]); say('atlas',len(P),'painted tris',{k_:round(float(np.linalg.norm(np.cross(P[oT==k_][:,1]-P[oT==k_][:,0],P[oT==k_][:,2]-P[oT==k_][:,0]),axis=1).sum()/2),2) for k_ in set(oT)},'m2')
R=SIZE; w=uvT.copy(); w[...,1]=1-w[...,1]; q=w*R-.5; fid=np.full((R,R),-1,np.int32); ba=np.zeros((R,R,2),F32); lo_=np.maximum(np.floor(q.min(1)-.6).astype(int),0); hi_=np.minimum(np.ceil(q.max(1)+.6).astype(int),R-1); a,b,c=q[:,0],q[:,1],q[:,2]; d=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1])
for i in range(len(q)):
    if abs(d[i])<1e-9: continue
    x0,y0=lo_[i]; x1,y1=hi_[i]; X=np.arange(x0,x1+1)-a[i,0]; Y=(np.arange(y0,y1+1)-a[i,1])[:,None]; u=(X*(c[i,1]-a[i,1])-(c[i,0]-a[i,0])*Y)/d[i]; v=((b[i,0]-a[i,0])*Y-X*(b[i,1]-a[i,1]))/d[i]; m=(u>=-.002)&(v>=-.002)&(u+v<=1.002)
    if m.any(): S1=fid[y0:y1+1,x0:x1+1]; S1[m]=i; ba[y0:y1+1,x0:x1+1][m]=np.stack([u[m],v[m]],-1)
m=fid>=0; f=fid[m]; bb=ba[m]; ww=np.stack([1-bb[:,0]-bb[:,1],bb[:,0],bb[:,1]],1); p=np.einsum('ij,ijk->ik',ww,P[f]); nrm=fnT[f]; kd=kT[f]; part=oT[f]; x,y,z=p.T; X_,Y_,Z_=x/K,y/K,z/K-Z0
e1,e2=P[:,1]-P[:,0],P[:,2]-P[:,0]; du1,dv1=(w[:,1]-w[:,0]).T; du2,dv2=(w[:,2]-w[:,0]).T; DD=du1*dv2-du2*dv1; DD=np.where(np.abs(DD)<1e-14,1e-14,DD); Tu=np.linalg.norm((e1*dv2[:,None]-e2*dv1[:,None])/DD[:,None],axis=1); Tv=np.linalg.norm((e2*du1[:,None]-e1*du2[:,None])/DD[:,None],axis=1); say('texels',round(m.mean(),3),'mm each',round(float(np.median(Tu[f]))/R*1000,2))
ed=np.minimum(cKDTree(np.array(EDG)).query(p,distance_upper_bound=.05,workers=-1)[0],.05)
# ---- how deep in a corner each spot lies, from Cycles
bk=bpy.context.scene.render.bake; sc=bpy.context.scene; sc.cycles.samples=12; im=bpy.data.images.new('AOX',R//2,R//2,float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'; dummy=bpy.data.images.new('NIL',4,4); 
if sc.world is None: sc.world=bpy.data.worlds.new('w')
sc.world.light_settings.distance=.22; OB['COL_pod'].hide_render=True
for mt in bpy.data.materials:
    if mt.use_nodes: n=mt.node_tree.nodes.new('ShaderNodeTexImage'); n.name='TMP'; n.image=im if mt.name.startswith('pod@') and mt.name[4]!='l' else dummy; mt.node_tree.nodes.active=n
bk.margin=4; bk.use_clear=True; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in PO_]; bpy.context.view_layer.objects.active=PO_[0]; bpy.ops.object.bake(type='AO')
ao=np.array(im.pixels[:],F32).reshape(R//2,R//2,-1)[::-1,:,0]; ao=ndi.gaussian_filter(ao,.8); ao=ndi.zoom(ao,2,order=1)[m]
for mt in bpy.data.materials:
    if mt.use_nodes: mt.node_tree.nodes.remove(mt.node_tree.nodes['TMP'])
say('corners')
if os.environ.get('KEEP'): # so that the paint can be tried again without building the pod again
    for k_,o in OB.items(): o.name=k_
    np.savez(os.environ['KEEP']+'.npz',R=R,LAB=LAB,Tu=Tu,Tv=Tv,fid=fid,ba=ba,m=m,p=p,nrm=nrm,kd=kd,part=part,ed=ed,ao=ao); bpy.ops.wm.save_as_mainfile(filepath=os.environ['KEEP']+'.blend')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'podcolor.py')).read())
