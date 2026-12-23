from vehlib import *
reset()
PC='paint#2f5d6b'; CR='paint#d8d1bc'; B=Part('BODY'); G=Part('GLASS_tractor')
# chassis, engine block, transmission
B.box((0,.9,.95),(.62,2.6,.5),'darkmetal',.05,2); B.box((0,-.75,1.0),(.8,1.1,.75),'darkmetal',.08,3); B.cyl((0,-.95,.95),.17,1.9,'darkmetal',16,'x'); B.box((0,2.05,.72),(1.5,.24,.22),'darkmetal',.05,2)
for i in range(6): B.cyl((.34,.4+.22*i,1.12),.055,.12,'rustmetal',10,'x'); B.cyl((-.34,.4+.22*i,1.12),.05,.10,'darkmetal',10,'x')
pipe_run(B,[(.42,.4,1.12),(.42,1.55,1.12)],.05,'rustmetal',False); B.box((-.42,1.0,.95),(.2,.7,.4),'darkmetal',.04,2); B.torus((0,2.30,1.15),.25,.02,'darkmetal',24,6,'y')
# hood: lofted crown with side louvres
def hood(u,v):
    a=(u-.5)*2; y=.35+2.25*v; w=.44-.05*v-.10*max(0,(v-.85)/.15)**2; h=1.92-.16*v-.16*max(0,(v-.86)/.14)**2; e=5; t=a*pi*.5; x=w*math.copysign(abs(math.sin(t))**(.42),a); z=1.28+(h-1.28)*abs(math.cos(t))**(.36); return(x,y,z)
B.grid(hood,32,18,PC); B.box((0,2.55,1.42),(.72,.06,.62),'darkmetal',.05,3); [B.box((0,2.59,1.17+.045*i),(.66,.02,.016),'steel',.003) for i in range(12)]; [headlamp(B,(s*.22,2.60,1.60),.065) for s in(-1,1)]
for s in(-1,1): [B.box((s*(.435-.02*i*.12),.75+.13*i,1.42),(.012,.08,.18),'darkmetal',.003) for i in range(9)]; B.box((s*.425,1.35,1.62),(.012,1.7,.05),CR,.003)
B.tube([(.52,.62,1.2),(.52,.62,2.1),(.52,.62,2.75),(.52,.56,2.9)],.055,'rustmetal',14); B.cyl((.52,.62,1.95),.09,.75,'darkmetal',16,bev=.02); B.cyl((-.50,.62,2.0),.085,.4,'darkmetal',16,bev=.02); B.tube([(-.5,.62,1.4),(-.5,.62,1.9)],.05,'darkmetal',12)
for i in range(7): B.box((-.36+.12*i,2.86,.72),(.10,.30,.42),PC,.03,2)
B.box((0,2.68,.72),(.8,.1,.2),'darkmetal')
# cab
fl=1.18; B.box((0,-.55,fl),(1.36,1.5,.06),'rubberfloor',col=True); 
for x,y,y2,x2 in((.66,.16,.05,.62),(.66,-1.22,-1.15,.62)): [B.tube([(s*x,y,fl),(s*(x+.04),y+(y2-y)*.4,fl+.65),(s*x2,y2,2.78)],.035,'darkmetal',8,smoothn=4) for s in(-1,1)]
[B.tube([(s*.70,-.60,fl+.35),(s*.62,-.58,2.78)],.028,'darkmetal',8) for s in(-1,1)]
B.box((0,-.55,2.86),(1.50,1.62,.16),CR,.07,4); B.box((0,-.55,2.775),(1.3,1.35,.03),'quilt#8c8a7c'); [B.box((s*.45,.27,2.83),(.22,.05,.1),'EMIT_fff2d8_4',.015,2) for s in(-1,1)]; [B.box((s*.45,-1.37,2.83),(.22,.05,.1),'EMIT_fff2d8_2',.015,2) for s in(-1,1)]; B.lathe([(.05,0),(.05,.09),(.03,.12),(0,.125)],'EMIT_ff8a1a_2',14,c=(.55,-.9,2.94))
G.grid(lambda u,v:((u-.5)*2*(.66-.03*v),.16-.10*v+.05*(1-(2*u-1)**2),fl+.10+1.46*v),8,3,'GLASS_window'); G.grid(lambda u,v:((u-.5)*2*(.66-.03*v),-1.22+.06*v,fl+.4+1.16*v),6,3,'GLASS_window',flip=True)
for s in(-1,1): G.grid(lambda u,v,s=s:(s*(.69-.06*v),-.62-.55*u,fl+.35+1.2*v),4,3,'GLASS_window',flip=s>0)
B.box((0,-1.22,fl+.2),(1.3,.05,.4),PC,.01); [B.box((s*.66,-.9,fl+.18),(.05,.6,.36),PC,.01) for s in(-1,1)]
B.box((0,-.72,1.52),(.52,.50,.14),'ribfab#3c3f3c',.05,4); B.box((0,-.97,1.88),(.50,.13,.64),'ribfab#3c3f3c',.05,4,rot=(-.12,0,0)); B.box((0,-.72,1.33),(.36,.36,.26),'rubber',.03,2); B.box((.42,-.62,1.55),(.18,.62,.36),'cabin#4b4f4a',.03,2); B.box((.42,-.60,1.735),(.15,.5,.006),'console',0,uvr=(.255,.26,.32,.49),face='+z'); [B.cyl((.38+.07*i,-.35,1.80),.012,.14,'steel',8) for i in range(2)]; [B.lathe([(0,-.02),(.02,0),(0,.025)],c,8,c=(.38+.07*i,-.35,1.88)) for i,c in enumerate(('PLAIN_b0301a_.4_0','PLAIN_d09a20_.4_0'))]
B.box((0,.02,1.62),(.42,.14,.34),'cabin#4b4f4a',.05,3); B.box((0,-.052,1.68),(.34,.004,.16),'console',0,uvr=(.505,.05,.745,.16)); B.box((.46,-.05,2.05),(.26,.03,.18),'darkmetal',.01,2,rot=(0,0,-.5)); B.box((.452,-.066,2.05),(.23,.004,.15),'SCR_field',0,rot=(0,0,-.5),uvr=(0,0,1,1))
# fenders, steps, tanks, hitch
for s in(-1,1):
    B.grid(lambda u,v,s=s:(s*(.70+.50*v),-.95+1.02*math.cos(pi*(.12+.68*u)),.95+1.02*math.sin(pi*(.12+.68*u))),18,3,PC,flip=s>0); B.box((s*.72,.55,.78),(.34,.95,.5),PC,.08,3)
    [B.box((s*.80,-.02,.42+.26*i),(.34,.26,.03),'grate',.004) for i in range(3)]; B.tube([(s*.72,.12,1.1),(s*.80,.16,1.6),(s*.72,.14,2.2)],.015,PC,8,smoothn=4); B.tube([(s*.7,.10,2.5),(s*1.05,.2,2.52)],.014,'darkmetal',8); B.box((s*1.10,.2,2.38),(.18,.03,.34),'darkmetal',.015,2)
B.box((0,-1.45,.55),(.12,.7,.08),'darkmetal',.01); [B.tube([(s*.3,-1.3,.9),(s*.42,-1.95,.62)],.035,PC,8) for s in(-1,1)]; [B.cyl((s*.3,-1.45,1.05),.05,.5,'steel',12,rot=(.7,0,0)) for s in(-1,1)]; B.colbox((0,.6,1.0),(1.1,4.6,1.7)); B.colbox((0,-.55,2.3),(1.4,1.6,1.4))
b=B.build(); g=G.build(); g.parent=b
for s,n in((-1,'l'),(1,'r')):
    d=Part('A_door_'+n,origin=(s*.69,-.60,0),parent=b); d.grid(lambda u,v,s=s:(s*(.01-.07*v*v),.05+.68*u-.09*v*u,fl+.06+1.5*v),4,4,'GLASS_window',flip=s<0); d.tube([(s*.01,.03,fl+.05),(s*.01,.74,fl+.05),(s*-.05,.64,2.72),(s*-.05,.03,2.72)],.02,'darkmetal',8,closed=True); d.box((s*.03,.62,fl+.65),(.03,.12,.03),'steel',.008); d.build()['door']=s*1.3
st=Part('A_steer',origin=(0,-.18,1.86),rot=(.7,0,0),parent=b); steering(st,.2); st.cyl((0,0,-.16),.028,.3,'darkmetal',10); st.build()
for n,x,y,R,w_,rm in(('fl',-.86,2.05,.62,.42,.33),('fr',.86,2.05,.62,.42,.33),('rl',-1.22,-.95,.95,.56,.52),('rr',1.22,-.95,.95,.56,.52)):
    w=Part('A_wheel_'+n,origin=(x,y,R),parent=b)
    with w.at(rz=pi if x<0 else 0): wheel(w,R,w_,rm,CR,'ag',8,18)
    w.build()
for n,l in dict(P_seat=(0,-.70,2.22),P_exit=(-1.9,0,0)).items(): empty(n,l,parent=b)
c=build_cols(); c.parent=b
if arg('ao'): bake_ao([o for o in bpy.data.objects if o.type=='MESH' and o.name!='COL' and 'GLASS' not in o.name],16,1.0,0)
if arg('shot'):
    c.hide_render=True; bpy.ops.mesh.primitive_plane_add(size=300); bpy.context.object.data.materials.append(mat('dirt')); q=bpy.context.object; render(SCR+'/tr.jpg',(5.2,5.6,2.4),(0,.4,1.3),35); bpy.data.objects.remove(q)
export('tractor')
