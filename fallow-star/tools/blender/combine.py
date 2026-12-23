from vehlib import *
reset()
PC='paint#b8862b'; CR='paint#d8d1bc'; DK='darkmetal'; B=Part('BODY'); G=Part('GLASS_combine')
def sec(u,v):
    P=[(-1.35,1.0),(-1.42,1.7),(-1.40,2.7),(-1.28,3.0),(1.28,3.0),(1.40,2.7),(1.42,1.7),(1.35,1.0)]; t=u*7; i=min(int(t),6); f=t-i; a,b=P[i],P[i+1]; y=1.25-5.0*v; k=1-.10*max(0,(v-.75)/.25)**2; dz=-.35*max(0,(v-.72)/.28)**2; z=a[1]+(b[1]-a[1])*f; return((a[0]+(b[0]-a[0])*f)*k,y,z+(dz if z>2 else 0))
B.grid(sec,28,16,PC); B.box((0,-1.2,1.0),(2.6,4.9,.08),DK); B.box((0,1.24,2.0),(2.7,.05,2.0),PC); B.box((0,-3.74,1.95),(2.5,.06,1.5),PC,.02); [B.box((s*1.425,-1.0-1.15*i,2.05),(.03,1.05,1.0),PC,.02,2) for s in(-1,1) for i in range(2)]; [B.box((s*1.445,-1.0-1.15*i+.0,2.35-.07*k),(.02,.75,.02),DK) for s in(-1,1) for i in range(2) for k in range(6)]; [B.box((s*1.435,-.2,2.72),(.02,2.6,.07),CR,.004) for s in(-1,1)]
# grain tank extension
for s in(-1,1): B.box((s*1.35,-.55,3.22),(.04,2.2,.56),PC,.006,1,rot=(0,s*.35,0)); B.box((0,-.55+s*1.12,3.22),(2.6,.04,.56),PC,.006,1,rot=(-s*.35,0,0))
B.grid(lambda u,v:((u-.5)*2.5,-1.6+2.1*v,3.12+.24*math.sin(pi*u)*math.sin(pi*v)),16,14,'gravel#d8a83a',tile=.35)
# engine deck, exhaust, ladder
B.box((0,-2.4,3.06),(2.1,1.5,.42),DK,.05,2); [B.box((-.8+.2*i,-2.4,3.29),(.1,1.2,.02),'steel') for i in range(9)]; B.tube([(.8,-2.0,3.2),(.8,-2.0,3.9),(.8,-2.12,4.02)],.07,'rustmetal',14); railing(B,[(-1.1,-3.1,2.95),(1.1,-3.1,2.95)],.7,CR,.8,False,False)
# cab
B.box((0,1.95,1.92),(1.72,1.36,.1),DK,.02); B.box((0,1.95,3.42),(1.9,1.65,.2),CR,.08,4); [B.box((-.7+.35*i,2.79,3.42),(.22,.04,.1),'EMIT_fff2d8_4',.012,2) for i in range(5)]; [B.lathe([(.05,0),(.05,.09),(.03,.12),(0,.125)],'EMIT_ff8a1a_2',12,c=(s*.8,1.4,3.52)) for s in(-1,1)]
for s in(-1,1): B.tube([(s*.84,2.62,1.95),(s*.86,2.60,2.6),(s*.80,2.52,3.36)],.03,DK,8,smoothn=3); B.tube([(s*.84,1.30,1.95),(s*.80,1.30,3.36)],.035,DK,8); G.grid(lambda u,v,s=s:(s*(.86-.05*v),1.32+1.28*u,1.98+1.36*v),4,3,'GLASS_window',flip=s<0); B.tube([(s*.85,2.5,3.2),(s*1.35,2.62,3.2)],.016,DK,8); B.box((s*1.42,2.62,2.98),(.22,.04,.42),DK,.02,2)
G.grid(lambda u,v:((u-.5)*2*(.84-.03*v),2.62+.16*(1-(2*u-1)**2)-.10*v,1.98+1.36*v),12,4,'GLASS_window'); B.box((0,1.80,2.36),(.54,.5,.14),'ribfab#3c3f3c',.05,4); B.box((0,1.56,2.72),(.52,.13,.62),'ribfab#3c3f3c',.05,4,rot=(-.12,0,0)); B.box((0,1.78,2.12),(.4,.4,.34),'rubber',.03,2); B.box((.44,1.95,2.42),(.18,.6,.28),'cabin#4b4f4a',.03,2); B.box((.60,2.35,2.72),(.04,.3,.22),DK,.01,2,rot=(0,0,-.3)); B.box((.578,2.343,2.72),(.004,.26,.18),'SCR_field',0,rot=(0,0,-.3),face='-x',uvr=(0,0,1,1))
with B.at(-1.28,1.62,.55): ladder(B,1.45,.5,CR)
B.box((-1.15,1.62,1.96),(.6,.9,.05),'grate',.004,col=True); railing(B,[(-1.44,1.18,1.98),(-1.44,2.06,1.98),(-.9,2.06,1.98)],.95,CR,.9,False,False)
# feeder house, axle
B.poly([(1.2,1.0),(1.2,1.75),(3.0,1.05),(3.0,.45)],PC,1.3,'x') if 0 else None
with B.at(-.65,0,0): B.poly([(1.2,1.0),(1.2,1.75),(3.05,1.05),(3.05,.42)],PC,1.3,'x',.02)
[B.cyl((s*.5,2.1,.95),.05,1.5,'steel',12,rot=(1.15,0,0)) for s in(-1,1)]; B.box((0,.45,.95),(2.6,.4,.4),DK,.05,2); B.box((0,-3.0,.72),(2.3,.24,.24),DK,.04,2); B.box((0,-3.7,1.15),(1.7,.5,.5),DK,.05,2,rot=(.4,0,0))
[pipe_run(B,[(s*1.47,.9,1.2),(s*1.47,-.8,1.25),(s*1.47,-2.8,1.5)],.03,'rubber',False) for s in(-1,1)]; [B.torus((1.47,-.6-1.4*i,1.45),.26-.06*i,.03,DK,24,8,'x') for i in range(2)]; [B.cyl((1.47,-.6-1.4*i,1.45),.24-.06*i,.03,'steel',20,'x') for i in range(2)]
B.colbox((0,-1.2,2.0),(2.8,5.0,2.2)); B.colbox((0,1.95,2.7),(1.8,1.6,1.6)); b=B.build(); g=G.build(); g.parent=b
# unloading auger (swings)
a=Part('A_unload',origin=(-1.35,1.0,3.05),parent=b); a.lathe([(.18,-.25),(.2,0),(.18,.12)],PC,16); a.cyl((0,-2.3,.12),.16,4.7,PC,18,'y',bev=.01); [a.cyl((0,-1.2*i-.3,.12),.175,.05,DK,18,'y') for i in range(4)]; a.box((0,-4.65,-.05),(.3,.35,.4),'rubber',.05,2); a.build()
# corn header
H=Part('A_header',origin=(0,3.05,.72),parent=b); W=6.0; n=8; H.box((0,.10,.12),(W,.10,.95),PC,.02,1); H.box((0,.45,-.32),(W,.8,.06),'steel',.01); [H.box((s*W/2,.4,.0),(.08,1.3,.9),PC,.02,2) for s in(-1,1)]; H.cyl((0,.10,.62),.07,W,PC,12,'x')
for i in range(n+1):
    x=-W/2+W*i/n; q=[(0.05,.17,.10,.36),(.75,.165,.02,.33),(1.3,.12,-.10,.22),(1.75,.06,-.26,.10),(1.95,.012,-.36,.02)]
    def sn(u,v,x=x):
        t=v*(len(q)-1); k=min(int(t),len(q)-2); f=t-k; f2=f; A=[q[k][j]+(q[k+1][j]-q[k][j])*f2 for j in range(4)]; an=pi*u; return(x+A[1]*math.cos(an),.75+A[0],A[2]+A[3]*math.sin(an)-.12)
    H.grid(sn,10,12,'PLAIN_b8862b_.45_0' if 0 else PC)
for i in range(n): x=-W/2+W*(i+.5)/n; H.box((x-.11,1.05,-.25),(.07,1.0,.05),'steel',.01); H.box((x+.11,1.05,-.25),(.07,1.0,.05),'steel',.01); [H.cyl((x+s*.05,1.0,-.33),.045,1.0,'steel',8,'y') for s in(-1,1)]
H.colbox((0,.9,0),(W,2.2,.9)); H.build()
r=Part('A_auger',origin=(0,3.62,.72),parent=b); r.cyl((0,0,0),.12,5.7,'steel',14,'x')
def fl(u,v): 
    L=2.8*u; a=L*2*pi/.55; R=.12+.17*v; return L,a,R
for s in(-1,1): r.grid(lambda u,v,s=s:(s*(2.8*(1-u)+.0),(.12+.17*v)*math.cos(s*u*2.8*2*pi/.55),(.12+.17*v)*math.sin(s*u*2.8*2*pi/.55)),90,1,'steel'); r.grid(lambda u,v,s=s:(s*(2.8*(1-u)+.006),(.12+.17*v)*math.cos(s*u*2.8*2*pi/.55),(.12+.17*v)*math.sin(s*u*2.8*2*pi/.55)),90,1,'steel',flip=True)
r.build()
for nme,x,y,R,w_,rm in(('fl',-1.62,.45,.95,.68,.5),('fr',1.62,.45,.95,.68,.5),('rl',-1.25,-3.0,.62,.42,.33),('rr',1.25,-3.0,.62,.42,.33)):
    w=Part('A_wheel_'+nme,origin=(x,y,R),parent=b)
    with w.at(rz=pi if x<0 else 0): wheel(w,R,w_,rm,CR,'ag',8,18)
    w.build()
for n_,l in dict(P_seat=(0,1.85,3.05),P_exit=(-2.6,1.6,0),P_chute=(0,-3.9,1.0)).items(): empty(n_,l,parent=b)
c=build_cols(); c.parent=b
if arg('ao'): bake_ao([o for o in bpy.data.objects if o.type=='MESH' and o.name!='COL' and 'GLASS' not in o.name],16,1.0,0)
if arg('shot'):
    c.hide_render=True; bpy.ops.mesh.primitive_plane_add(size=300); bpy.context.object.data.materials.append(mat('dirt')); q=bpy.context.object; render(SCR+'/co.jpg',(8,9.5,3.4),(0,.4,1.6),32); bpy.data.objects.remove(q)
export('combine')
