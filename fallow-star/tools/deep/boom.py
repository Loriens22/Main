"""The east side of the aerostat on Jupiter: a gangway over nothing, the davit SWIFT hangs from, a blackboard, and a glass blister in which the forecaster lies in a brass bed, because at two and a half times your own weight one does. Same origin as o_aero."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from craftlib import *; from props import railing
import numpy as np; from sculpt import march,to_mesh,co,faces,smin,smax,ell,rc,ss as sst,noise as sn
reset(); pi=math.pi; YE='paint#c7a02c'; ST='steel'; DK='hull#45423d'; WH='hull#cfcabb'; BR='brass'; WD='wood#8a6238'; RD='paint#a8261c'
def flesh(p,f,lo,hi,h,m,tris,tile=.6,mfn=None):
    v,t=march(f,lo,hi,h); ob=to_mesh("tmpf",v,t,tris); C=co(ob.data).copy(); T_=faces(ob.data).copy(); bpy.data.objects.remove(ob); M=p.stack[-1]; vs=[p.bm.verts.new(M@V(c)) for c in C.tolist()]; a,b,c=C[T_[:,0]],C[T_[:,1]],C[T_[:,2]]; n=np.cross(b-a,c-a); ax=np.abs(n).argmax(1); mid=(a+b+c)/3
    for i,q in enumerate(T_.tolist()):
        try: fc=p.bm.faces.new([vs[j] for j in q])
        except ValueError: continue
        fc.smooth=True; fc.material_index=p.mi(mfn(mid[i],n[i]) if mfn else m); u_,w_=((1,2),(0,2),(0,1))[ax[i]]
        for l_,j in zip(fc.loops,q): l_[p.uv].uv=(C[j][u_]/tile,C[j][w_]/tile)
PARTS=[]; P0=Part
def Part(*a,**k): q=P0(*a,**k); PARTS.append(q); return q
XE,YB=16.42,3.0; p=Part('GANG')
railing(p,[(XE,4.40,0),(XE,YB+.62,0)],1.15); railing(p,[(XE,YB-.62,0),(XE,-4.40,0)],1.15)
# the gangway: two channels, grating, rails that end where the hull begins
X1=22.55
for s in(-1,1): p.box(((XE+X1)/2-.6,YB+s*.58,-.14),(X1-XE+1.6,.07,.18),DK,.01); railing(p,[(XE,YB+s*.62,0),(X1-.05,YB+s*.62,0)],1.05)
for i in range(9): p.box((XE+.3+i*.72,YB,-.16),(.06,1.16,.10),DK)
p.box(((XE+X1)/2,YB,-.02),(X1-XE,1.12,.04),'grate',0); p.box((X1-.03,YB,-.01),(.07,1.2,.07),YE,.01); [p.box((X1-.07-.0*i,YB-.5+.2*i,.022),(.12,.09,.012),'PLAIN_16140f_.8_0',0) for i in range(6)]
[p.tube([(XE-.1,YB+s*.5,-1.0),(X1-1.6,YB+s*.5,-.22)],.05,ST,10) for s in(-1,1)]
for s in(-1,1): # two steps down to the hatch
    p.box((X1+.16,YB+s*.33,-.30),(.05,.05,.62),ST,.008); 
for z in(-.22,-.44): p.box((X1+.20,YB,z),(.20,.66,.035),'grate',.004)
p.colbox(((XE+X1)/2,YB,-.08),(X1-XE+.3,1.2,.16)); p.colbox((X1+.02,YB,.55),(.06,1.2,1.1))
[p.box((XE+1.2+2.2*k,YB+s*.66,1.09),(.09,.05,.07),'EMIT_ffc65a_7',.015) for k in range(3) for s in(-1,1)]
# davit
MX,MY=17.05,4.35; p.box((MX,MY,.05),(.62,.62,.10),DK,.02); p.box((MX-.35,MY,-.18),(1.3,.5,.34),DK,.03); [p.cyl((MX+a*.23,MY+b*.23,.11),.035,.04,ST,6) for a in(-1,1) for b in(-1,1)]; p.cyl((MX,MY,.16),.24,.14,WH,30,bev=.03); p.lathe([(.17,.2),(.16,1.6),(.145,2.68),(.17,2.72)],WH,30,c=(MX,MY,0),cap=False)
HX=24.2-.42; tip=V((HX,YB,2.92)); el=V((MX,MY,2.95)); 
def jib(u,v): q=(tip-el); a=2*pi*u; c=el+q*v; up=V((0,0,1)); sd=q.cross(up).normalized(); r=.15-.06*v; b=.22*math.sin(pi*v); return tuple(c+up*(math.sin(a)*r*1.25+b)+sd*(math.cos(a)*r*.8))
p.grid(jib,24,20,WH,closed_u=True); [p.torus(tuple(el+(tip-el)*t+V((0,0,.22*math.sin(pi*t)))),.16-.06*t,.012,RD,24,6,'x') for t in(.22,.24,.70,.72)]; p.cyl(tuple(el),.21,.52,WH,30,bev=.05); p.cyl(tuple(el+V((0,0,.30))),.12,.10,BR,24,bev=.02); p.tube([tuple(el+V((0,0,-1.1))),tuple(el+(tip-el)*.36+V((0,0,.06)))],.05,ST,12)
for s in(-1,1): p.box(tuple(tip+V((.0,s*.075,-.02))),(.34,.02,.36),DK,.01)
SH=Part('A_sheave',origin=tuple(tip+V((0,0,-.02)))); SH.lathe([(.10,-.045),(.155,-.045),(.135,-.012),(.135,.012),(.155,.045),(.10,.045)],BR,30,'y',cap=False); SH.cyl((0,0,0),.10,.07,DK,20,'y'); p.cyl(tuple(tip+V((0,0,-.02))),.028,.22,ST,14,'y')
# the winch on the mast, with a crank for days when the power is out
p.box((MX,MY-.30,1.25),(.34,.26,.42),'hull#5f6f6a',.03,3); W=Part('A_winch',origin=(MX,MY-.30,1.30)); W.lathe([(.17,-.36),(.17,-.33),(.09,-.31),(.09,-.17),(.17,-.15),(.17,-.12)],ST,26,'y',(0,-.0,0),cap=False); [W.torus((0,-.17-.022*i,0),.10,.013,'hemp',26,7,'y') for i in range(7)]; W.tube([(0,-.36,0),(0,-.42,0),(.26,-.42,0)],.016,ST,10); W.cyl((.26,-.50,0),.022,.14,WD,12,'y',bev=.006)
# what hangs on the rope. origin at the hook's throat
H=Part('A_dhook',origin=(HX,YB,.35)); H.box((0,0,.46),(.10,.09,.20),YE,.02,3); H.cyl((0,0,.40),.03,.10,ST,16); H.tube([(0,0,.36),(0,0,.27),(.085,0,.17),(.08,0,.04),(0,0,-.02),(-.08,0,.05)],.026,DK,12,smoothn=4); H.tube([(-.08,0,.06),(-.03,0,.20)],.010,ST,8); H.torus((0,0,.58),.05,.014,ST,18,8,'y')
# the blackboard
with p.at(15.2,-1.4,0,rz=pi/2+.35):
    [p.box((s*.52,0,.95),(.05,.05,1.9),WD,.008) for s in(-1,1)]; [p.box((s*.52,.24,.45),(.04,.04,1.05),WD,.006,1,rot=(.5,0,0)) for s in(-1,1)]; p.box((0,-.03,1.36),(1.12,.03,.86),'PLAIN_1d2622_.85_0',.004); [p.box((0,-.045,1.36+s*.44),(1.18,.05,.05),WD,.008) for s in(-1,1)]; [p.box((s*.58,-.045,1.36),(.05,.05,.93),WD,.008) for s in(-1,1)]; p.box((0,-.09,.93),(1.0,.09,.02),WD,.004); [p.cyl((-.3+.12*i,-.10,.95),.009,.07,('PLAIN_f0ece0_.9_0','PLAIN_d8b0a0_.9_0')[i%2],8,'x') for i in range(3)]; p.colbox((0,.08,.95),(1.2,.5,1.9))
for i,(t,z,h,w) in enumerate((('TODAY: WIND^',1.66,.13,.8),('TOMORROW: WIND^',1.50,.12,.94),('SUNDAY: WASHING^',1.33,.12,.98),('DO NOT LEAN ON THE RAIL^',1.13,.07,.9),('IT IS TIRED TOO^',1.04,.07,.62))):
    d=Part(f'DECAL_{t}_bb{i}'); 
    with d.at(15.2,-1.4,0,rz=pi/2+.35): d.grid(lambda u,v:((u-.5)*w,-.0475,z+(v-.5)*h),2,1,f'DECAL_{t}',uvfn=lambda u,v:(u,v),flip=False)
# ---- the blister
BX,BY=12.75,8.05; ang=math.atan2(BY,BX); b=Part('BED')
with p.at(BX,BY,0,rz=ang+pi/2):
    p.lathe([(1.62,0),(1.62,.16),(1.56,.20),(1.46,.20),(1.46,.05)],BR,64,cap=False); p.lathe([(1.60,0),(0,.0)],'wood#6b4a2c',48,c=(0,0,.045),cap=False)
    for i in range(8): a=pi*i/8; p.tube([(1.54*math.cos(t)*math.cos(a),1.54*math.cos(t)*math.sin(a),.2+1.42*math.sin(t)) for t in [pi*k/26 for k in range(27)]],.016,BR,8)
    p.torus((0,0,.2+1.42*math.sin(.62)),1.54*math.cos(.62),.014,BR,56,8); p.lathe([(0,1.68),(.10,1.67),(.13,1.62),(.06,1.60)],BR,20,cap=False); p.colbox((0,0,.8),(2.3,2.3,1.6)); p.colbox((0,0,.8),(3.1,1.2,1.6)); p.colbox((0,0,.8),(1.2,3.1,1.6))
g=Part('GLASS_blister')
with g.at(BX,BY,0,rz=ang+pi/2),g.look((0,0,8)): g.grid(lambda u,v:(1.50*math.cos(v*pi/2)*math.cos(2*pi*u),1.50*math.cos(v*pi/2)*math.sin(2*pi*u),.2+1.40*math.sin(v*pi/2)),56,18,'GLASS_clear',closed_u=True)
with b.at(BX,BY,.05,rz=ang+pi/2):
    HB,LX=.40,1.0 # head at +x
    for x,h in((-.98,.62),(.98,.86)):
        for y in(-.40,.40): b.cyl((x,y,h/2),.020,h,BR,14); b.lathe([(0,.045),(.026,.03),(.03,0),(.02,-.03),(0,-.034)],BR,16,c=(x,y,h+.02),cap=False)
        b.tube([(x,-.40,h-.05),(x,-.2,h+.05),(x,.2,h+.05),(x,.40,h-.05)],.014,BR,10,smoothn=5); [b.cyl((x,y,(h+.28)/2),.009,h-.26,BR,8) for y in(-.24,-.12,0,.12,.24)]
    for y in(-.40,.40): b.box((0,y,.28),(1.94,.03,.07),BR,.006)
    b.box((0,0,.36),(1.90,.78,.16),'ticking',.05,4)
    flesh(b,lambda X,Y,Z:smin(np.sqrt(((X-.72)/1)**2+((Y)/1.55)**2+((Z-.50)/.38)**2)*.8-.17,9,.02),(.40,-.45,.36),(1.0,.45,.66),.022,'linen#f0ebdc',2600,.12)
    # the quilt lies on her: a cloth laid over legs, hips and feet, twelve patches by seven
    def body(x,y):
        Z=np.linspace(.90,.44,93); X=np.full_like(Z,x); Y=np.full_like(Z,y); E=lambda c,r,k:(np.sqrt(((X-c[0])/r[0])**2+((np.abs(Y)-c[1])/r[1])**2+((Z-c[2])/r[2])**2)-1)*k
        f=smin(smin(E((-.02,0,.47),(.58,.23,.15),.13),E((-.62,.09,.47),(.36,.10,.10),.09),.08),E((-.93,.10,.53),(.09,.055,.13),.055),.07)-.03; w=np.where(f<0)[0]; return Z[w[0]] if len(w) else .44
    NX,NY=96,72; HT_=np.array([[body(.50-1.56*u/NX,-.42+.84*v/NY) for v in range(NY+1)] for u in range(NX+1)]); 
    for _ in range(5): q=np.pad(HT_,1,'edge'); HT_=np.maximum(HT_,(q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/4)
    def qu(u,v):
        x=.50-1.56*u; t=(v-.5)*2; w=t*.66; e=.42; y=max(-e,min(e,w)); h=float(HT_[min(NX,int(round(u*NX))),min(NY,int(round((y+e)/(2*e)*NY)))])+.012; o=abs(w)-e
        z=h+.006*math.sin(x*23+t*5)*math.sin(t*9+x*4)+.004*abs(math.sin(u*pi*12))*abs(math.sin(v*pi*7))
        if o>0: z=.452-max(0,o-.02)+.0; y=math.copysign(e+.02+.012*math.sin(x*17)*min(1,o*8),w); 
        if x<-1.0: z-=(-1.0-x)*2.2
        return(x,y,z)
    b.grid(qu,NX,84,None,mfn=lambda u,v:('quilt#c26a4a','quilt#e8dcc0','quilt#7f97a8','quilt#e8dcc0','quilt#d9b45a','quilt#e8dcc0')[(int(u*12)+(int(v*7)%2)*3+2*(int(v*7)//2))%6],tile=.62); b.grid(lambda u,v:(lambda q:(q[0],q[1]*(1-.006),q[2]-.012))(qu(u,v)),NX,42,'linen#d8d2c0',flip=True)
    # Nan: a knitted hat, a chin, a pair of field glasses and both elbows
    SK='skin#d8a68c'; WO='knit#8a4a5a'; GR='felt#4a5f6a'
    flesh(b,lambda X,Y,Z:smin(smin((np.sqrt(((X-.70)/.105)**2+(Y/.078)**2+((Z-.625)/.088)**2)-1)*.08,(np.sqrt(((X-.617)/.036)**2+(Y/.034)**2+((Z-.662)/.030)**2)-1)*.03,.03),smin((np.sqrt(((X-.690)/.022)**2+(Y/.013)**2+((Z-.716)/.020)**2)-1)*.013,(np.sqrt(((X-.60)/.10)**2+(Y/.05)**2+((Z-.585)/.05)**2)-1)*.045,.03),.014),(.45,-.12,.48),(.84,.12,.76),.0065,SK,5200,.2)
    flesh(b,lambda X,Y,Z:np.maximum((np.sqrt(((X-.735)/.125)**2+(Y/.098)**2+((Z-.612)/.108)**2)-1)*.098+.0016*np.sin(np.arctan2(Y,Z-.61)*34),-(X-.715)-.25*(Z-.62)),(.60,-.14,.46),(.90,.14,.76),.008,WO,3600,.16); b.lathe([(0,.035),(.030,.024),(.036,0),(.026,-.028),(0,-.034)],'felt#e8dcc0',16,'x',(.875,0,.60),cap=False); b.torus((.700,0,.615),.098,.017,'knit#e8dcc0',30,9,'x')
    for s in(-1,1): # arms up, holding the glasses to where the eyes are
        b.tube([(.50,s*.20,.52),(.42,s*.27,.66),(.40,s*.265,.74)],.047,GR,14,smoothn=5); b.tube([(.40,s*.265,.74),(.53,s*.17,.80),(.655,s*.075,.815)],.038,GR,14,smoothn=5); b.torus((.640,s*.086,.812),.034,.011,'knit#e8dcc0',18,8,'x'); flesh(b,lambda X,Y,Z,s=s:(np.sqrt(((X-.682)/.040)**2+((Y-s*.062)/.024)**2+((Z-.822)/.030)**2)-1)*.024,(.62,-.10,.77),(.74,.10,.87),.006,SK,700,.2); [b.tube([(.690+.011*k,s*.080,.815),(.694+.011*k,s*.066,.853),(.694+.011*k,s*.036,.858)],.0072,SK,8,smoothn=3) for k in range(-2,2)]
        b.lathe([(0,-.001),(.020,0),(.022,.03),(.024,.075),(.030,.10),(.031,.150),(.027,.152),(.026,.146),(0,.144)],'leather#2c2622',22,c=(.690,s*.034,.725),cap=False); b.cyl((.690,s*.034,.8705),.0255,.003,'PLAIN_1c3a4a_.05_.3',20); b.torus((.690,s*.034,.872),.0275,.0022,BR,22,6)
    b.box((.690,0,.80),(.030,.040,.018),BR,.004); b.cyl((.690,0,.80),.009,.055,BR,12)
    # within reach: a wireless, a barograph, a mug, and the seaweed, which is usually right
    b.box((.30,-.98,.20),(.62,.44,.40),WD,.02,2); b.box((.18,-.98,.52),(.32,.20,.24),'wood#6b3f22',.03,3); b.cyl((.12,-.875,.53),.065,.01,'canvas#c9b48a',20,'y'); [b.cyl((.25,-.872,.47+.07*i),.018,.02,BR,14,'y') for i in range(2)]; b.box((.18,-.877,.60),(.20,.006,.03),'EMIT_ffd890_2',0)
    b.box((.47,-.99,.42),(.20,.16,.02),WD,.004); b.cyl((.42,-.99,.51),.045,.12,'PLAIN_efe6cc_.8_0',26); [b.tube([(.42+.046*math.cos(a),-.99+.046*math.sin(a),.49+.018*math.sin(a*3)) for a in [k*.2-2.6 for k in range(18)]],.0012,'PLAIN_3a2a6a_.6_0',4)]; b.tube([(.52,-.99,.46),(.465,-.99-.03,.50)],.003,BR,6); b.cyl((.52,-.99,.46),.02,.05,BR,16)
    b.lathe([(0,.41),(.036,.41),(.040,.50),(.035,.50),(.033,.425),(0,.425)],'enamel#e8e4d8',22,c=(-.02,-.86,0),cap=False); b.torus((-.02,-.814,.455),.024,.005,'enamel#e8e4d8',18,7,'x')
    b.tube([(.2,.98,1.18),(.2,.98,1.02)],.002,ST,4)
    for k in range(5): b.grid(lambda u,v,k=k:(.2+.05*(k-2)*v+(u-.5)*.045*(1-.4*v)*(1+.3*math.sin(v*22)),.98+.022*math.sin(v*9+k*2+u*3),1.02-(.42+.07*(k%3))*v),3,18,'leather#4a4a1c'); b.grid(lambda u,v,k=k:(.2+.05*(k-2)*v+(u-.5)*.045*(1-.4*v)*(1+.3*math.sin(v*22)),.98+.022*math.sin(v*9+k*2+u*3),1.02-(.42+.07*(k%3))*v),3,18,'leather#5a5a26',flip=True)
    b.lathe([(0,.03),(.10,.028),(.13,.0),(.12,-.02),(0,-.02)],BR,30,'y',(-.42,-1.12,.86),cap=False); b.cyl((-.42,-1.085,.86),.105,.006,'enamel#efe8d6',30,'y'); b.box((-.42,-1.08,.88),(.006,.004,.09),RD,0,1,rot=(0,.6,0))
    # one of a pair of slippers, not worn since March
    for s in(0,1): b.grid(lambda u,v,s=s:(-.35-.26*v,-.62+s*.14+(.045+.012*math.sin(v*pi))*math.cos(2*pi*u)*(math.sin(pi*(.08+.86*v))**.4),.045+.04*math.sin(2*pi*u)*(1 if math.sin(2*pi*u)>0 else .35)*(math.sin(pi*(.08+.86*v))**.4)*(1.0 if v>.42 else .45)),20,16,'felt#a8382c',closed_u=True)
# ---- a very small washing line
a,c=V((MX,MY,1.92)),V((BX+1.0,BY+1.1,1.95)); 
for s in(1,): p.cyl((c.x,c.y,1.0),.022,2.0,WD,12); p.box((c.x,c.y,.03),(.26,.26,.06),DK,.01)
sg=lambda t:a.lerp(c,t)-V((0,0,.16*4*t*(1-t))); p.tube([tuple(sg(i/24)) for i in range(25)],.006,'hemp',6); dr=(c-a).normalized(); dr=V((dr.x,dr.y,0)).normalized(); nr=V((-dr.y,dr.x,0))
def hung(t,out,m): # a flat small garment from an outline function u,v -> (along, down)
    o=sg(t); q=Part(f'A_wash{int(t*100)}',origin=tuple(o)); f=lambda u,v:(lambda x,z:tuple(dr*x+nr*(.02*math.sin(z*9+t*20)+.012*math.sin(x*14))+V((0,0,-z))))(*out(u,v)); q.grid(f,10,14,m); q.grid(f,10,14,m,flip=True); [q.box(tuple(dr*x+V((0,0,.01))),(.014,.014,.07),WD,.002) for x in(-.10,.10)]
hung(.16,lambda u,v:((u-.5)*(.13 if v<.62 else .13+0*v)+(.0 if v<.62 else (v-.62)*.30),v*.34),'knit#a8382c'); hung(.30,lambda u,v:((u-.5)*.40,v*.30),'linen#e8e2d0'); hung(.47,lambda u,v:((u-.5)*(.62 if v<.28 else .40),v*.52),'linen#8fa8c4'); hung(.63,lambda u,v:((u-.5)*(.13)+(0 if v<.62 else (v-.62)*.30),v*.34),'knit#e8dcc0'); hung(.80,lambda u,v:((u-.5)*.34*(1 if v<.3 else 1+.0*v),v*.42),'felt#c23a2c')
# windsock: a sock
m=(16.6,-4.0); p.cyl((m[0],m[1],1.7),.03,3.4,ST,14); p.box((m[0],m[1],.03),(.3,.3,.06),DK,.01); WS=Part('A_sock',origin=(m[0],m[1],3.30)); WS.torus((.26,0,0),.17,.010,ST,26,6,'x'); WS.tube([(0,0,0),(.09,0,0)],.012,ST,8); [WS.tube([(.09,0,0),(.26,.17*math.cos(a),.17*math.sin(a))],.006,ST,5) for a in(0,2.1,4.2)]
def wsk(u,v,o=0.): a_=2*pi*u; r=(.17-.05*v)*(1+.05*math.sin(v*17+a_*2))*(1 if v<.95 else .6)+o; x=.26+1.05*v if v<.7 else .26+.735+(v-.7)*.75; z=-.10*v*v-(0 if v<.7 else (v-.7)*1.25); return(x+(0 if v<.7 else r*math.sin(a_)*.5),r*math.cos(a_),z+r*math.sin(a_))
WS.grid(wsk,26,26,None,closed_u=True,mfn=lambda u,v:'knit#e8dcc0' if int(v*9)%2 else 'knit#a8382c'); WS.grid(lambda u,v:wsk(u,v,-.006),26,26,None,closed_u=True,mfn=lambda u,v:'knit#cfc3a8' if int(v*9)%2 else 'knit#7c2a22',flip=True)
empty('P_boat',(24.2,YB,-1.55)); empty('P_stand',(X1-1.1,YB,0)); empty('P_nan',(BX-1.5,BY-1.6,1.2)); empty('P_board',(15.0,-1.5,1.4)); empty('P_side',(21.0,-6.5,3.2)); empty('P_tip',tuple(tip)); empty('P_lamp0',(MX,MY,3.4)); empty('P_low',(30,-9,-7)); p.box((MX,MY,3.46),(.16,.16,.12),'EMIT_fff0d6_8',.03)
objs=[q.build() for q in PARTS if len(q.bm.faces)]; build_cols()
if arg('look'):
    T_='/tmp/claude-0/s/694743953794/scratchpad/'; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('COL') or 'GLASS' in o.name]
    render(T_+'boom_a.jpg',(26,-10,6),(18.5,3.5,.3),30,(1000,640),24,sun=(-.4,-.5,.7),sun_e=3,sky=(.62,.68,.72),sky_e=.9); render(T_+'boom_b.jpg',(BX-1.7,BY-2.9,2.2),(BX,BY,.55),30,(1000,640),24,sun=(-.4,-.5,.7),sun_e=3,sky=(.62,.68,.72),sky_e=.9); sys.exit(1)
orient_all(skip=('GLASS_blister',)); bake_ao([o for o in objs if not o.name.startswith(('GLASS','DECAL'))],24,1.2); export('boom')
