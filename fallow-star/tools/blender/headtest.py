from kit import *; import time,human; from sculpt import *
reset(); t=time.time(); bpy.context.scene.render.engine='CYCLES'
ms={}
def pl(n,c,r=.5):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; return m
for i,k in enumerate((dict(),dict(fem=1,jaw=.88,lips=1.25,brow=.75,nose=.88,cheek=1.15,wide=.965))):
    H=human.Head(**k); f=H.world(H.full); v,tr=march(f,(-.12,-.125,1.44),(.12,.140,1.775),.0011,True); print('march',len(v),len(tr),round(time.time()-t,1)); v,tr=components(v,tr); o=to_mesh('h',v,tr,20000,f); print('mesh',len(o.data.polygons),round(time.time()-t,1)); o.data.materials.append(pl('s',(.55,.33,.24))); o.location=(i*.32,0,0)
    for s in(-1,1): bpy.ops.mesh.primitive_uv_sphere_add(radius=human.ER,location=(i*.32+s*human.EY[0]*H.k['wide'],human.EY[1]+human.Y0,human.EY[2]+human.Z0),segments=32,ring_count=16); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(pl('e',(.7,.68,.64),.05))
hd=human.Hand(); v,tr=march(hd.f_,(-.07,-.06,-.19),(.04,.09,.07),.0011); o=to_mesh('hand',v,tr,3500,hd.f_); o.data.materials.append(pl('s',(.55,.33,.24))); o.location=(.62,0,1.70)
HD=o
S=SCR if 'SCR' in globals() else '/tmp'
render(S+'/ht0.jpg',(.16,1.15,1.63),(.16,0,1.60),62,(900,620),40,sun=(.55,.7,.6),sun_e=3,sky_e=.5)
render(S+'/ht1.jpg',(.95,.85,1.66),(.16,0,1.60),62,(900,620),40,sun=(.55,.7,.6),sun_e=3,sky_e=.5)
HD.location.z=9
render(S+'/ht4.jpg',(1.3,.02,1.62),(.32,0,1.60),70,(900,620),40,sun=(.75,.5,.6),sun_e=3,sky_e=.5)
HD.location.z=1.70
render(S+'/ht2.jpg',(1.05,.30,1.66),(.62,0,1.62),62,(450,620),30,sun=(.9,.4,.6),sun_e=3,sky_e=.5); render(S+'/ht3.jpg',(.19,.30,1.66),(.62,0,1.62),62,(450,620),30,sun=(-.9,.4,.6),sun_e=3,sky_e=.5)
