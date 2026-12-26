"""cinder_look.py OUT.jpg gap NAME[:grade] ... : the rocks side by side in low red light"""
from cinder import *
def put(n,g,x,rot=0.):
    d=np.load(f'{OUT}/{n}.npz'); k=f'_{g}'; o=mesh(n+k,d['v'+k],d['t'+k]); me=o.data; me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set(d['n'+k].tolist()); m=bpy.data.materials.new(n+k); m.use_nodes=True; nt=m.node_tree; b=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(.16,.115,.105,1); b.inputs['Roughness'].default_value=.55
    if g=='0':
        me.uv_layers.new(name='UVMap').data.foreach_set('uv',d['uv'].ravel()); I=d['I']; im=bpy.data.images.new(n,I.shape[1],I.shape[0],is_data=True); q=np.ones(I.shape[:2]+(4,),F); q[...,:3]=I[::-1].astype(F)/255; xy=q[...,:2]*2-1; q[...,2]=np.sqrt(np.clip(1-(xy**2).sum(-1),0,1))*.5+.5; q[...,1]=1-q[...,1]; im.pixels.foreach_set(q.ravel()); im.pack(); i=nt.nodes.new('ShaderNodeTexImage'); i.image=im; nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(i.outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],b.inputs['Normal'])
    me.materials.append(m); o.location=(x,0,0); o.rotation_euler=(0,0,rot); return o
if __name__=='__main__':
    out,gap,L=sys.argv[1],float(sys.argv[2]),sys.argv[3:]; kit.reset(); n=len(L)
    for i,q in enumerate(L): a=(q+':0').split(':'); put(a[0],a[1],(i-(n-1)/2)*gap,float(a[2]) if len(a)>3 else 0)
    bpy.ops.mesh.primitive_plane_add(size=4000); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.10,.07,.065,1); g.data.materials.append(m)
    s=bpy.data.lights.new('s','SUN'); s.energy=5.5; s.color=(1,.62,.48); s.angle=.03; so=bpy.data.objects.new('s',s); so.rotation_euler=(math.radians(62),0,math.radians(float(os.environ.get('SUN','58')))); bpy.context.scene.collection.objects.link(so); w=bpy.context.scene.world or bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.50,.62,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
    H=float(os.environ.get('H','56')); W=max(gap*n,H*1.1); asp=W/H/1.06; ry=620; rx=int(ry*asp); lens=60; D=H*1.06*lens/(36*ry/max(rx,ry)); kit.render(out,(0,-D,H*.36),(0,0,H*.46),lens,(rx,ry),24)
