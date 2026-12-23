from vehlib import *
reset()
PC='paint#8a9a86'; C2='paint#d8d1bc'; B=Part('BODY'); G=Part('GLASS_truck')
AR=[(1.72,.47,.40),(-1.62,.47,.40)]; hw=.94
belt=lambda y:1.02+.02*math.sin((y+2.6)*.6)
def xf(y,z): t=(z-.42)/.65; return hw*(1-.05*max(0,(y-1.5)/1.2)**2)+.035*math.sin(pi*min(1,max(0,t*.95+.03)))-.03*max(0,t-.75)*4*.25-(.012 if .60<z<.66 else 0)
# sides: front fender, rocker+door, bed
ys=arch_ys(.98,2.62,[(1.72,.47)]); 
def half(p):
    side(p,arch_ys(.98,2.62,[(1.72,.47)]),arch_z(.42,AR),belt,xf,PC,12); side(p,arch_ys(-2.66,-.32,[(-1.62,.47)]),arch_z(.42,AR),lambda y:1.06,xf,PC,12); side(p,[-.32+.13*i for i in range(11)],lambda y:.36,lambda y:.46,lambda y,z:hw-.02,PC,1)
    for c,r,h in AR:
        P=[(xf(c-r*math.cos(pi*i/20),h+r*math.sin(pi*i/20))+.004,c-r*math.cos(pi*i/20),h+r*math.sin(pi*i/20)) for i in range(21)]; p.tube([(P[0][0],P[0][1],.40)]+P+[(P[-1][0],P[-1][1],.40)],.016,PC,6)
        def liner(u,v,c=c,r=r,h=h): a=pi*u; return(hw-.02-.42*v,c-(r-.01)*math.cos(a),h+(r-.01)*math.sin(a))
        p.grid(liner,18,2,'darkmetal'); p.box((hw-.44,c,h+.15),(.02,2*r,.75),'darkmetal')
    # hood half with crown + fender shoulder
    def hood(u,v): y=1.0+1.60*v; x=(hw-.02-.045*max(0,(y-1.5)/1.2)**2)*u; z=1.155-.055*v**2.2+.02*math.cos(u*pi*.5)-.125*max(0,(u-.62)/.38)**2.6+(.012 if .16<u<.22 else 0); return(x,y,z)
    p.grid(hood,24,14,PC)
half(B); B.mirror_x()
B.box((0,2.60,.74),(1.80,.05,.62),PC,.02,2); B.box((0,.93,1.115),(1.72,.22,.06),'darkmetal',.01); B.box((0,.99,.9),(1.76,.04,.5),'darkmetal')
# nose: grille, bezel, bumper, lamps
B.box((0,2.635,.80),(1.70,.05,.42),C2,.02,2); B.box((0,2.655,.80),(1.02,.035,.29),'darkmetal',.01); [B.box((0,2.678,.68+.04*i),(1.0,.02,.014),'steel',.004) for i in range(7)]; [B.box((-.48+.12*i,2.672,.80),(.012,.02,.28),'steel') for i in range(9)]
def nose(u,v): x=(u-.5)*2*.885; return(x,2.60+.035*(1-v),1.0+.105*v-.095*max(0,(abs(u-.5)*2-.62)/.38)**2.6)
B.grid(nose,20,3,PC,flip=True)
for s in(-1,1): headlamp(B,(s*.67,2.655,.81),.10); B.box((s*.67,2.662,.655),(.2,.03,.05),'EMIT_ff9a30_.6',.008)
def bump(p,y,z,w,f): 
    p.poly([(-.02,-.09),(.03,-.09),(.055,-.05),(.055,.05),(.03,.09),(-.02,.09)],'steel',.01,'x') if 0 else p.box((0,y,z),(w,.06,.17),'steel',.028,3); [p.box((s*(w/2-.02),y-f*.12,z),(.05,.28,.15),'steel',.02,2) for s in(-1,1)]; [p.cyl((s*.38,y+f*.035,z),.022,.02,'darkmetal',10,'y') for s in(-1,1)]
bump(B,2.74,.50,1.92,1); bump(B,-2.74,.52,1.9,-1); B.box((0,-2.78,.52),(.34,.012,.13),'PLAIN_c9b98a_.5_0',.004)
# cowl, cab shell
def cowl(u,v): x=(u-.5)*2*.9; return(x,1.02-.12*v,1.155+.02*math.cos((u-.5)*pi)+.01*v-.12*max(0,(abs(u-.5)*2-.68)/.32)**2.6)
B.grid(cowl,20,2,PC,flip=False)
A0,A1,RT=(.90,1.17),(.42,1.735),1.80
def roof(u,v): x=(u-.5)*2; y=.44-1.02*v; q=max(0,(abs(x)-.80)/.2); e=max(0,(v-.86)/.14); e2=max(0,(.10-v)/.1); return(x*(.80),y,RT+.022*math.cos(x*1.4)-.07*q**2-.05*e**2-.045*e2**2)
B.grid(roof,20,16,PC); B.grid(lambda u,v:tuple(V(roof(u,v))-V((0,0,.035))),20,8,'canvas#9c937c',flip=True)
for s in(-1,1):
    B.tube([(s*.885,.92,1.10),(s*.80,.46,1.755)],.032,PC,8); B.tube([(s*.79,.44,1.755),(s*.79,-.56,1.745)],.03,PC,8); B.tube([(s*.79,-.55,1.745),(s*.86,-.40,1.05)],.05,PC,8); 
    B.box((s*.90,-.37,.75),(.06,.12,.72),PC,.015,2); B.box((s*.90,.97,.75),(.05,.06,.7),PC,.01)
B.box((0,-.60,1.40),(1.56,.03,.04),PC); B.box((0,-.42,.78),(1.8,.05,.62),PC,.01); B.box((0,-.50,1.12),(1.68,.16,.06),PC,.02,2); B.box((0,-.565,1.72),(1.58,.06,.07),PC,.02,2)
G.grid(lambda u,v:((u-.5)*2*(.85-.075*v),A0[0]+(A1[0]-A0[0])*v-.04*(abs(u-.5)*2)**2,A0[1]+(A1[1]-.0-A0[1])*v),12,5,'GLASS_window'); G.grid(lambda u,v:((u-.5)*2*(.80-.04*v),-.455-.105*v,1.14+.56*v),8,3,'GLASS_window',flip=True)
[B.tube([(s*.05,.93,1.19),(s*.42-.0,.70,1.46)],.007,'rubber',6) for s in(-1,1)]
# bed
B.box((0,-1.56,.70),(1.62,2.12,.04),'deck',.004,w=True); [B.box((s*.83,-1.56,.88),(.05,2.16,.40),PC,.01,2) for s in(-1,1)]; B.box((0,-.49,.88),(1.7,.05,.40),PC,.01,2); [B.box((s*.88,-1.56,1.075),(.15,2.24,.035),PC,.014,2) for s in(-1,1)]
B.box((0,-2.655,.86),(1.62,.05,.42),PC,.014,2); B.box((0,-2.685,.86),(1.3,.012,.26),PC,.01,2); B.box((0,-2.69,.99),(.18,.02,.04),'steel',.008)
for s in(-1,1): B.box((s*.89,-2.675,.82),(.08,.04,.26),'EMIT_b01810_1.2',.01); B.box((s*.89,-2.68,.72),(.075,.04,.06),'PLAIN_d9d5c8_.2_0',.008); [B.box((s*.70,-1.1-.6*i,.66),(.07,.12,.12),'steel',.01) for i in range(0)]
for x in(-.55,-.2,.2,.55): B.box((x,-1.56,.724),(.03,2.1,.012),'steel',.003)
# cargo
with B.at(-.45,-2.1,.725,rz=.2): crate(B,.6,.5,.4)
with B.at(.45,-1.0,.725,rz=-.3): bag(B,.7,.45,.28,'canvas#b7a681')
with B.at(.52,-1.9,.725): drum(B,'7a5a2a') if 0 else pcase(B,.7,.45,.35,'cabin#6b7466')
B.torus((0,-.75,.79),.24,.022,'canvas#a08d62',28,8); B.torus((.01,-.74,.83),.23,.022,'canvas#a08d62',28,8)
# chassis
for s in(-1,1): B.box((s*.42,-.05,.42),(.08,5.1,.12),'darkmetal',.01)
for y in(1.72,-1.62): B.cyl((0,y,.39),.045,1.5,'darkmetal',12,'x'); 
B.lathe([(.05,-.12),(.14,-.05),(.14,.05),(.05,.12)],'darkmetal',16,'x',c=(0,-1.62,.39)); B.tube([(.3,1.4,.34),(.3,.2,.30),(.34,-1.1,.32),(.5,-2.0,.40),(.62,-2.7,.34)],.028,'rustmetal',10,smoothn=5); B.box((.33,-.2,.30),(.22,.7,.13),'rustmetal',.05,3); B.box((-.35,.9,.42),(.5,.8,.35),'darkmetal',.05,2)
B.box((0,.25,.42),(1.7,1.5,.04),'rubberfloor'); B.box((0,.86,.66),(1.7,.04,.55),'darkmetal'); B.box((0,.42,.50),(.36,1.0,.16),'rubberfloor',.06,3)
# interior
IC='cabin#6d6656'; B.box((0,.80,1.02),(1.68,.26,.2),IC,.05,3); B.box((0,.70,.92),(1.66,.16,.16),IC,.04,3); B.box((-.40,.665,1.04),(.46,.03,.17),'darkmetal',.012,2); B.box((-.40,.648,1.04),(.42,.004,.14),'console',0,uvr=(.505,.05,.745,.13)); B.box((.05,.655,1.03),(.30,.03,.19),'darkmetal',.012,2); B.box((.05,.638,1.03),(.27,.004,.16),'SCR_gps',0,uvr=(0,0,1,1)); [B.cyl((-.05+.05*i,.628,.915),.014,.03,'steel',10,'y') for i in range(5)]; B.box((.52,.625,.93),(.4,.02,.13),IC,.01,2); B.box((.52,.61,.965),(.05,.02,.02),'steel',.004)
for s in(-1,1): B.lathe([(.05,0),(.045,.01),(.0,.012)],'darkmetal',14,'y',c=(s*.74,.655,1.03),rot=(0,0,pi))
B.box((0,-.02,.66),(1.56,.56,.2),'ribfab#6e4a3a',.06,4); B.box((0,-.30,1.0),(1.56,.16,.62),'ribfab#6e4a3a',.06,4,rot=(-.18,0,0)); B.box((0,-.05,.5),(1.5,.5,.14),'darkmetal'); [B.box((x,.0,.79),(.05,.3,.012),'darkmetal',.004) for x in(-.2,.2)]
B.tube([(.06,.62,.55),(.08,.56,.78),(.06,.48,.92)],.012,'steel',8,smoothn=4); B.lathe([(0,-.03),(.026,-.015),(.028,.01),(0,.03)],'rubber',12,c=(.06,.48,.94)); [B.box((-.40+.14*i,.80,.56),(.07,.02,.11),'rubber',.006,2,rot=(-.5,0,0)) for i in range(3)]
B.box((0,.52,1.70),(.24,.02,.07),'darkmetal',.01,2); B.box((0,.508,1.70),(.21,.004,.05),'PLAIN_b9c4c8_.03_1'); [B.box((s*.42,.50,1.735),(.5,.16,.016),'canvas#9c937c',.006,2,rot=(.5,0,0)) for s in(-1,1)]; B.box((0,-.05,1.752),(.12,.08,.02),'EMIT_ffe6b8_1',.004)
B.colbox((0,0,.7),(1.9,5.3,.7)); B.colbox((0,-.05,1.35),(1.7,1.2,.9))
body=B.build(); g=G.build(); g.parent=body
for s,n in((-1,'l'),(1,'r')):
    d=Part('A_door_'+n,origin=(s*(hw+.01),.96,0),parent=body); 
    def dx(y,z,s=s): return s*(xf(y+.96,z)-hw-.01+.006)
    side(d,[-1.27+.127*i for i in range(11)],lambda y:.47,lambda y:belt(y+.96)+.01,dx,PC,12,flip=s<0); side(d,[-1.27+.127*i for i in range(11)],lambda y:.47,lambda y:belt(y+.96)+.01,lambda y,z,s=s:s*(-.085),IC,3,flip=s>0)
    d.box((-s*.04,-.005,.76),(.09,.02,.56),PC); d.box((-s*.04,-1.265,.76),(.09,.02,.56),PC); d.box((-s*.04,-.63,1.045),(.09,1.26,.03),PC,.01); d.box((-s*.04,-.63,.47),(.09,1.26,.03),PC,.01)
    d.box((s*.035,-1.12,.93),(.03,.15,.035),'steel',.01,2); d.box((-s*.11,-.62,.80),(.05,.42,.06),IC,.02,3); d.cyl((-s*.10,-.35,.66),.02,.04,'steel',10,'x'); d.tube([(-s*.12,-.35,.66),(-s*.12,-.27,.62)],.008,'steel',6); d.box((-s*.09,-.75,.60),(.012,.9,.16),'canvas#7a705a',.004)
    d.tube([(-s*.045,-.08,1.06),(-s*.125,-.50,1.725),(-s*.135,-1.22,1.71),(-s*.06,-1.27,1.06)],.016,PC,8); d.tube([(-s*.05,-.30,1.06),(-s*.11,-.36,1.50)],.011,'darkmetal',6)
    def wg(u,v,s=s): y0=-.10-.40*v; return(s*(-.05-.085*v),y0+(-1.25-y0)*u,1.06+.655*v)
    d.grid(wg,6,4,'GLASS_window',flip=s<0); d.tube([(s*.02,-.10,1.08),(s*.13,-.08,1.15),(s*.16,-.10,1.22)],.010,'steel',8); d.box((s*.17,-.10,1.27),(.16,.04,.2),'darkmetal',.02,3); d.box((s*.17,-.124,1.27),(.14,.004,.17),'PLAIN_b9c4c8_.03_1',0)
    d.build()['door']=s*1.1
st=Part('A_steer',origin=(-.40,.50,1.02),rot=(1.05,0,0),parent=body); steering(st,.2); st.cyl((0,0,-.14),.03,.24,'darkmetal',12); st.build()
for n,x,y in(('fl',-.80,1.72),('fr',.80,1.72),('rl',-.80,-1.62),('rr',.80,-1.62)):
    w=Part('A_wheel_'+n,origin=(x,y,.39),parent=body); 
    if x<0:
        with w.at(rz=pi): wheel(w)
    else: wheel(w)
    w.build()
for n,l in dict(P_seat=(-.40,-.02,1.32),P_exit=(-1.6,.3,0),P_lampL=(-.67,2.7,.81),P_lampR=(.67,2.7,.81),P_seat2=(.42,-.02,1.32)).items(): empty(n,l,parent=body)
col=build_cols(); col.parent=body
if arg('ao'): bake_ao([o for o in bpy.data.objects if o.type=='MESH' and o.name!='COL' and 'GLASS' not in o.name],24,1.0,0)
if arg('shot'):
    col.hide_render=True; bpy.ops.mesh.primitive_plane_add(size=300); bpy.context.object.data.materials.append(mat('dirt')); q=bpy.context.object
    render(SCR+'/t1.jpg',(4.2,5.6,1.7),(0,.2,.8),35); render(SCR+'/t2.jpg',(-.40,-.25,1.38),(-.1,1.5,1.05),18,sky_e=1.5); bpy.data.objects.remove(q)
export('truck')
