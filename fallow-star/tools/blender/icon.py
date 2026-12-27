"""The badge of the game, for a home screen: the ring of the ship over a ploughed field, with one star low behind it. SCR/icon.jpg; tools/icon.mjs cuts the sizes"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from kit import *
reset(); P=Part('badge')
# furrows that run to one point
N=22
for i in range(-N,N+1):
    P.grid(lambda u,v,i=i:(i*.50+(u-.5)*.50, -3.4+v*v*60, -1.06+.13*math.cos((u-.5)*2*pi)+.004*math.sin(v*v*190+i*2.1+u*5)),15,420,'soil#8a6446',smooth=True)
# the ring: a worked rim, a groove, sixteen joints, the mast through it
R=1.16; P.lathe([(R-.105,-.10),(R-.12,-.07),(R-.12,.07),(R-.105,.10),(R-.03,.10),(R-.018,.082),(R+.018,.082),(R+.03,.10),(R+.105,.10),(R+.12,.07),(R+.12,-.07),(R+.105,-.10),(R+.03,-.10),(R+.018,-.082),(R-.018,-.082),(R-.03,-.10),(R-.105,-.10)],'PLAIN_d99a3c_.24_1',160,'y',(0,0,.42),cap=False)
for k in range(16):
    a=(k+.5)*2*pi/16; c=(math.cos(a)*R,0,.42+math.sin(a)*R)
    with P.at(*c,0,-a,0): P.box((0,0,0),(.275,.232,.045),'PLAIN_8a5a22_.34_1',.012,2)
P.cyl((0,0,.42),.034,3.7,'PLAIN_efe6cf_.3_.6',40,'z',.01)
for z,r in((.42,.12),(2.2,.055),(-1.36,.055)): P.cyl((0,0,z),r,.10,'PLAIN_efe6cf_.3_.6',40,'z',.02)
P.build() if hasattr(P,'build') else None
import mathutils
bpy.ops.mesh.primitive_uv_sphere_add(radius=.95,segments=64,ring_count=32,location=(0,40,-.15)); s=bpy.context.object; s.data.materials.append(mat('EMIT_ffe2b4_30'))
sc=bpy.context.scene; sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; nt=sc.world.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); se=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],se.inputs[0]); nt.links.new(se.outputs[2],r.inputs[0]); nt.links.new(r.outputs[0],bg.inputs[0]); E=r.color_ramp.elements; E[0].position=0; E[0].color=(.62,.25,.075,1); E[1].position=.52; E[1].color=(.004,.010,.014,1); e=E.new(.10); e.color=(.22,.085,.045,1); e=E.new(.26); e.color=(.022,.030,.036,1)
def lamp(p,e,c,s,look=(0,0,.4)): l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=c; l.size=s; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(V(look)-V(p)).to_track_quat('-Z','Y').to_euler()
lamp((-3.4,-3.2,4.4),260,(1,.93,.82),1.2,(0,0,.9)); lamp((4.2,-2.0,1.6),110,(.55,.75,.9),1.4,(0,0,.9)); lamp((0,30,2.2),9000,(1,.62,.28),1.6,(0,0,-.2))
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); c.lens=62; o.location=(0,-6.3,.30); o.rotation_euler=(V((0,0,.40))-V(o.location)).to_track_quat('-Z','Y').to_euler(); sc.camera=o
sc.render.resolution_x=sc.render.resolution_y=1024; sc.cycles.samples=int(os.environ.get('SPP','160')); sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.image_settings.file_format='PNG'; sc.render.filepath=SCR+'/icon.png'; bpy.ops.render.render(write_still=True)
