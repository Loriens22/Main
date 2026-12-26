# building, baking, pictures and export; runs inside ladybird.py
EXO=[p.build() for p in EX]+[p.build() for p in MVX+GRS]; FLD=[o for o in bpy.data.objects if o.get('field')]
bpy.data.objects['A_no1'].hide_render=False; [setattr(bpy.data.objects[f'A_no{k}'],'hide_render',True) for k in(2,3,4)]
def fin(): orient_all(skip={o.name for o in FLD}|{o.name for o in bpy.data.objects if o.get('field')}); weigh([o for o in bpy.data.objects if o.type=='MESH' and not o.get('field') and not o.name.startswith('COL')])
def pose(down=True,steps=False,door=False):
    g=0 if down else 1
    for s in('fl','fr','rl','rr'): bpy.data.objects['A_gear_'+s].location.z=1.2*g; bpy.data.objects['A_gearm_'+s].location.z=.6*g
    bpy.data.objects['A_leg_a'].location.z=.60*g; bpy.data.objects['A_leg_b'].location.z=1.20*g
    st,sx,pl,d=[bpy.data.objects[n] for n in('A_steps','A_stepx','A_plat','A_door_out')]
    if steps: pl.location.y=.68; st.location=(-1.66,2.06,-1.50); st.rotation_euler=(-TH,0,0); sx.location=st.location; sx.rotation_euler=st.rotation_euler
    else: pl.location.y=0; st.location=(-1.66,-.15,-1.50); st.rotation_euler=(0,0,0); sx.location=(-1.66,-.15-1.28,-1.50-.0); sx.rotation_euler=(0,0,0)
    d.location=(DO[0]-(1.02 if door else 0),DO[1]+(.16 if door else 0),DO[2])
VW={'f':((0,8.22,.0),(0,0,-.62),30.,(1108,813)),  # picture 28
    'q':((5.9,5.2,1.55),(.35,0,-.05),34,(1108,842)),  # picture 27
    'b':((-5.2,-6.2,1.9),(0,0,-.7),30,(1000,750)),'u':((4.2,5.0,-6.0),(0,0,-1.6),30,(1000,750)),'d':((-4.6,6.2,.4),(-1.6,.6,-1.3),32,(1000,750)),'t':((1.6,4.6,5.2),(0,0,.6),32,(1000,750)),'l':((-2.2,4.4,.2),(-2.4,0,-.4),30,(1000,750)),'w':((3.6,4.6,-2.6),(2.4,1.0,-2.5),30,(1000,750))}
if arg('shot'):
    pose(True); gr=Part('GRD'); gr.box((0,0,GRD-.05),(60,60,.1),'PLAIN_3a3b3d_.8_0'); gro=gr.build()
    fin(); 0 and ([o for o in bpy.data.objects if o.type=='MESH' and not o.get('field') and not o.name.startswith('COL')])
    VI={'i0':((0,-.95,.25),(0,1.2,-.35),17),'i1':((1.5,-.45,.45),(-1.7,.1,-.35),17),'i2':((-1.5,-.45,.45),(1.7,-.1,-.35),17),'i3':((-1.95,.1,.45),(-2.6,-1.0,-.2),14),'i4':((-2.9,-.3,.45),(-1.7,.3,-.3),15),'i5':((1.7,.1,.45),(2.7,.0,-.3),14),'i6':((0,.36,.07),(0,1.3,-.10),17),'i7':((0,.7,.4),(0,-1.4,-.1),15)}
    for k,(c,l,le) in VI.items():
        if arg(k): pose(True); [setattr(l_,'hide_render',l_.get('set')=='B') for l_ in bpy.data.objects if l_.type=='LIGHT']; render(SCR+f'/lb_{k}.jpg',c,l,le,(800,560),int(os.environ.get('N',24)),sun=(.3,.8,1.0),sun_e=1.5,sky_e=.25,expo=float(os.environ.get('EX',0)))
    [setattr(l_,'hide_render',True) for l_ in bpy.data.objects if l_.type=='LIGHT']
    for k,(c,l,le,rs) in VW.items():
        if not arg(k): continue
        pose(k in'fdwbt' or k=='l',k=='d',k=='d'); gro.hide_render=k in'qu'
        sc_=.62 if arg('small') else 1; render(SCR+f'/lb_{k}.jpg',c,l,le,(int(rs[0]*sc_),int(rs[1]*sc_)),int(os.environ.get('N',14)),sun=(.3,.8,1.0) if k!='q' else (-.2,.55,.75),sun_e=2.6,sky_e=.55,expo=0)
    bpy.data.objects.remove(gro)

if arg('bake') or arg('export'):
    fin(); from solkit import bake_two
    pose(False)
    AR=[o for o in IN if o.name.startswith('R_')]; FU=[o for o in IN if o.name.startswith('F_')]; MI=[o for o in IN if o.name.startswith('A_')]; OUT=[o for o in EXO+FLD if not o.name.startswith(('GLASS','R_','F_'))]
    if arg('bake'): bake_two(AR,FU,'ladybird',int(os.environ.get('LMS',1024)),int(os.environ.get('SPP',48)),int(os.environ.get('VS',48)))
    for o in IN: o.hide_render=True
    if arg('bake') or arg('ao'):
        for o in bpy.data.objects:
            if o.name[:4] in('A_no',) : o.hide_render=False
        bake_ao(OUT,24,.9)
    for o in bpy.data.objects: o.hide_render=False
    for o in OUT: o.hide_render=True
    if arg('bake') or arg('ao'): bake_ao(MI,12,.6)
    for o in bpy.data.objects: o.hide_render=False
    pose(True); d_=bpy.data.objects['A_door_in']; d_['slide']=.76
    from collections import Counter
    c=Counter(); [c.update({o.name[:9]:sum(len(q.vertices)-2 for q in o.data.polygons)}) for o in bpy.data.objects if o.type=='MESH']; print('line',c.most_common(24),flush=True)
    export('ladybird')
