"""What stands about on Nivalith besides ice: the forerunner that fell asleep, an echo sounder with a drop weight, a marker for a place to build, and a small table with three mugs.
python niprops.py [noexp] [shot NAME ...]"""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fieldkit import *
import fieldkit; K_=fieldkit.K_
SN='PLAIN_e6edf4_.86_0'; IC='PLAIN_b9d6e6_.14_0'; W3='paint#c3cdd6'
def cap(p,cx,cy,cz,R,h,k,sy=1.2,m=SN,lip=.02):
    """snow with a rounded edge that hangs over a little"""
    def f(u,v): a=2*pi*u; q=R*sin(v*pi/2)**.75*(1+.12*sin(a*2+k[0])+.06*sin(a*3+k[1])+.025*sin(a*7+k[2])+.010*sin(a*13)); return (cx+q*cos(a),cy+q*sin(a)*sy,cz-lip*v**6+h*cos(v*pi/2)**.62*(1+.10*sin(a*3+k[3])*sin(v*pi)))
    p.grid(f,44,10,m,closed_u=True); p.lathe([(0,0),(R*.92,0),(R*.92,-.004),(0,-.004)],m,20,c=(cx,cy,cz-.002)) if False else None
def icicle(p,c,L,r,rg):
    P=[(0,0)]+[(r*(1-t)**.8*(1+.16*sin(t*19+c[0]*50))+.0012,-L*t) for t in [i/9 for i in range(10)]]+[(0,-L*1.01)]; p.lathe(P[::-1],IC,9,c=(c[0]+rg.uniform(-.004,.004),c[1],c[2]))
def rime(p,a,b,n,L,rg,wind=(0,-1,0)):
    """feathers of frost that have grown against the wind along a pipe"""
    for i in range(n):
        t=(i+.5)/n; c=[a[j]+(b[j]-a[j])*t for j in range(3)]; l=L*rg.uniform(.6,1.15); s=rg.uniform(-.5,.5); d=(wind[0]*l+s*.35*l,wind[1]*l,wind[2]*l+rg.uniform(-.2,.35)*l); w=.022*rg.uniform(.7,1.3)
        q=[c[0]+d[0]*.55,c[1]+d[1]*.55,c[2]+d[2]*.55]; p.tube([c,q],.0085,SN,6); p.tube([q,(c[0]+d[0],c[1]+d[1],c[2]+d[2])],.0050,SN,5)
        for e in(-1,1): p.tube([q,(q[0]+e*w*.9+d[0]*.22,q[1]+d[1]*.22,q[2]+d[2]*.22+.008)],.0042,SN,5)
# ---------------------------------------------------------------- NIMBUS 3. Its wheels have frozen to the stone
HD=(-.26,-.52,1.44)
def nim3():
    p=P_('nim3',5); r=random.Random(7); T=M.Translation((0,0,-.05))@Euler((.015,.022,0)).to_matrix().to_4x4()
    with p.at(0,0,-.05,rx=.015,ry=.022):
        rover(p,'NIMBUS 3',wp=W3,gr='PLAIN_3b444c_.7_.2',arm=False,head=False)
        # the arm is folded on its chest, a lamp in its hand
        A=[(.30,-.56,.80),(.40,-.80,.98),(.12,-.96,.86),(-.02,-.86,.80)]; [p.tube([A[i],A[i+1]],.022-.002*i,'paint#7d94a8',14) for i in range(3)]; [p.cyl(c,.036,.07,BR,20,'x') for c in A[:3]]; [p.torus(c,.036,.005,BK,20,6,'x') for c in A[:3]]; cable(p,[(.24,-.54,.80),(.32,-.62,1.00),(.42,-.80,1.04),(.26,-.90,.96),(.10,-.98,.92)],.007)
        p.lathe([(0,0),(.045,0),(.050,.012),(.050,.030),(.044,.034),(.044,.13),(.050,.135),(.050,.150),(.020,.175),(0,.175)],DM,24,c=(-.05,-.86,.64)); p.lathe([(0,.036),(.040,.036),(.040,.130),(0,.130)],'EMIT_bfe0ff_2',20,c=(-.05,-.86,.64)); p.tube([(-.095,-.86,.79),(-.05,-.86,.85),(-.005,-.86,.79)],.004,ST,8,smoothn=4)
        # collars of ice round the wheels, icicles under the deck
        for s in(-1,1):
            for y in(-.62,.04,.62): cap(p,s*.60,y,.035,.30,.13,[r.uniform(0,6) for _ in range(4)],1.05,IC,.05)
            for i in range(9): icicle(p,(s*.425,-.60+.145*i+r.uniform(-.03,.03),.49),r.uniform(.05,.19),r.uniform(.008,.014),r)
    p.colbox((0,0,.40),(1.35,1.6,.9)); p.colbox((-.26,-.52,1.1),(.36,.24,.9)); p.build(36)
    c=T@V(HD); print('HEAD3 game',[round(c.x,4),round(c.z,4),round(-c.y,4)])
    h=Part('A_nh3',None,origin=(X0['nim3']+c.x,c.y,c.z)); h.cyl((0,0,-.012),.034,.03,BR,20); h.tube([(0,0,0),(0,-.012,.05)],.018,DM,12); h.box((0,-.03,.105),(.38,.17,.15),W3,.020,3); h.box((0,-.03,.188),(.42,.23,.012),'PLAIN_3b444c_.7_.2',.004,2)
    for q in(-1,1): h.lathe([(0,0),(.050,0),(.054,.012),(.054,.070),(.045,.072),(.043,.034),(0,.030)],BK,28,rot=(pi/2,0,0),c=(q*.092,-.106,.110)); h.lathe([(0,.033),(.040,.033),(.030,.045),(.014,.050),(0,.051)],'GLASS_lens',22,rot=(pi/2,0,0),c=(q*.092,-.106,.110)); h.torus((q*.092,-.160,.110),.036,.0032,'EMIT_a9d4ff_2',28,8,'y'); h.torus((q*.092,-.178,.110),.050,.004,ST,28,6,'y')
    h.box((0,-.118,.070),(.07,.012,.020),BK,.003,2); [h.box((-.024+.012*i,-.1255,.070),(.006,.003,.012),ST,0) for i in range(5)]; h.tube([(.17,.02,.19),(.185,.03,.36)],.0035,ST,6); h.lathe([(0,0),(.008,.002),(.008,.012),(0,.014)],OR,10,c=(.185,.03,.36))
    # a knitted cap of insulation: somebody packed it well
    h.lathe([(.205,.0),(.212,.012),(.205,.024),(.20,.03)],'felt#8a4a3a',40,c=(0,-.03,.186),cap=False) if False else None; h.build(40)
    # what falls off when it is woken: snow on the deck, on its head, ice in the dish, feathers on the mast
    D=[('0',(-.16,-.10,.782)),('1',(.20,.24,.782)),('2',(.26,.46,1.075)),('3',(-.26,-.545,1.634)),('4',(-.26,-.52,1.10)),('5',(.02,-.52,.785))]
    for n,c0 in D:
        c=T@V(c0); q=Part('A_rime'+n,None,origin=(X0['nim3']+c.x,c.y,c.z)); k=[r.uniform(0,6) for _ in range(4)]; print('RIME',n,[round(c.x,4),round(c.z,4),round(-c.y,4)])
        if n=='0': cap(q,0,0,0,.30,.115,k,1.35)
        if n=='1': cap(q,0,0,0,.24,.085,k,1.25)
        if n=='2': cap(q,0,0,.0,.215,.10,k,1.0)
        if n=='3': cap(q,0,0,0,.215,.105,k,.62); [icicle(q,(-.18+.045*i,-.105,.004),r.uniform(.03,.10),r.uniform(.005,.009),r) for i in range(9)]
        if n=='4': [rime(q,(dx,0,-.28),(dx,0,.28),22,.13,r,(w,-.9,0)) for dx,w in((-.018,-.35),(.018,.35),(0,0))]
        if n=='5': cap(q,0,0,0,.17,.06,k,.7); rime(q,(-.16,-.02,.02),(.30,-.02,.02),10,.08,r)
        q.build(40)
# ---------------------------------------------------------------- the echo sounder: a weight falls on a plate, the ice answers
def echo():
    p=P_('echo',4); r=random.Random(3); p.cyl((0,0,.015),.30,.030,DM,48,bev=.006); p.torus((0,0,.032),.27,.008,YE,48,8); bolts(p,(0,0,.034),.235,12,.011); p.cyl((0,0,.055),.085,.05,ST,32,bev=.008); cap(p,.10,.22,-.01,.26,.05,[1,2,3,4],.7)
    for a in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3):
        c,s=cos(a),sin(a); p.tube([(c*.105,s*.105,.03),(c*.105,s*.105,1.72)],.014,ST,16); p.box((c*.105,s*.105,.045),(.05,.05,.03),BR,.005,2,rot=(0,0,a)); p.tube([(c*.24,s*.24,.03),(c*.10,s*.10,.62)],.009,YE,10); [p.cyl((c*.105,s*.105,z),.019,.024,BR,16) for z in(.55,1.10,1.66)]
        p.tube([(c*.24,s*.24,.03),(c*.52,s*.52,.0)],.010,YE,10); foot(p,(c*.55,s*.55,-.02),.06,.06)
    [p.torus((0,0,z),.105,.007,DM,36,8) for z in(.62,1.14)]; p.cyl((0,0,1.735),.135,.045,GR,36,bev=.006); p.cyl((0,0,1.80),.070,.09,WP,28,bev=.012); p.lathe([(0,0),(.032,0),(.034,.012),(.026,.035),(0,.040)],'EMIT_ff7a4a_4',20,c=(0,0,1.845)); knob(p,(.105,0,1.80),.026,.030,BK,'x'); p.torus((0,0,1.757),.10,.006,YE,36,6)
    [p.box((.0905*cos(pi/2+pi/3),.0905*sin(pi/2+pi/3),.20+.05*i),(.004,.018 if i%5 else .034,.003),OR,0,rot=(0,0,pi/2+pi/3)) for i in range(28)]
    p.tube([(0,-.10,.95),(0,-.235,.95)],.013,DM,10); vis(p,(0,-.27,.98),.28,.22,'SCR_echo',WH,.07); p.box((.19,-.27,.98),(.07,.06,.10),OR,.010,3); p.cyl((.19,-.303,.995),.018,.018,BK,22,'y'); p.torus((.19,-.302,.995),.021,.003,ST,22,6,'y')
    # six small ears round it, on one cable
    for i in range(6):
        a=2*pi*i/6+.3; R=1.05+.12*(i%2); c=(R*cos(a),R*sin(a)); p.lathe([(0,0),(.048,0),(.050,.008),(.044,.034),(.020,.044),(.014,.064),(0,.066)],[OR,YE][i%2],22,c=(c[0],c[1],-.004)); p.lathe([(0,-.09),(.006,-.06),(.008,0),(0,0)],ST,8,c=(c[0],c[1],0)); cable(p,[(c[0],c[1],.052),(c[0]*.86,c[1]*.86+.03,.012),(c[0]*.6-.05*sin(a),c[1]*.6+.05*cos(a),.006),(.24*cos(a),.24*sin(a),.040)],.0055)
    p.colbox((0,0,.92),(.34,.34,1.84)); p.build(36)
    a=Part('A_ram',None,origin=(X0['echo'],0,.085)); a.lathe([(0,0),(.055,0),(.066,.012),(.068,.05),(.060,.060),(.060,.235),(.068,.245),(.068,.29),(.058,.30),(0,.30)],DM,36); a.torus((0,0,.15),.0605,.006,OR,36,8); a.torus((0,0,.27),.0685,.004,ST,36,6); a.torus((0,0,.335),.024,.006,ST,20,8,'x'); [a.cyl((.105*cos(q),.105*sin(q),.15),.022,.05,BR,18) for q in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]; [a.box((.082*cos(q),.082*sin(q),.15),(.06,.016,.03),DM,.003,1,rot=(0,0,q)) for q in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]; a.build(40)
# ---------------------------------------------------------------- a marker for a place to build on
def pin():
    p=P_('pin',2.4); p.lathe([(0,-.30),(.012,-.24),(.020,-.02),(.020,.0),(0,0)],ST,14); p.lathe([(0,0),(.085,0),(.088,.010),(.040,.030),(.024,.050),(0,.050)],OR,28); p.tube([(0,0,.04),(0,0,.70)],.016,WP,18); p.tube([(0,0,.68),(0,0,1.36)],.011,ST,16); p.cyl((0,0,.69),.022,.05,BR,20); knob(p,(.028,0,.69),.011,.016,BK,'x',12); [p.cyl((0,0,z),.0166,.07,OR,18) for z in(.20,.42)]
    p.box((0,.0,1.20),(.30,.010,.20),'PLAIN_d1622a_.5_0',.004,2); p.box((0,-.0065,1.20),(.27,.002,.17),'DECAL_BUILD HERE?^',0,uvr=(0,0,1,1),face='-y'); p.box((0,.0065,1.20),(.27,.002,.17),'DECAL_BUILD HERE?^',0,uvr=(0,0,1,1),face='+y'); p.cyl((0,0,1.38),.030,.035,DM,24,bev=.004); p.lathe([(0,0),(.028,0),(.030,.020),(.024,.055),(.010,.070),(0,.071)],'EMIT_9fe8ff_6',22,c=(0,0,1.398)); p.tube([(.018,0,1.39),(.024,.012,1.62)],.002,ST,6); [p.box((.0,.036*s,1.375),(.05,.004,.03),'solar',0,tile=.4) for s in(-1,1)]; p.build(36)
# ---------------------------------------------------------------- a table for whoever comes
def table():
    p=P_('table',3); p.box((0,0,.70),(.86,.50,.026),W3,.008,3); p.box((0,0,.682),(.80,.44,.014),DM,.003,1); [p.tube([(x*.38,y*.20,.68),(x*.42,y*.24,.01)],.013,DM,12) for x in(-1,1) for y in(-1,1)]; [p.lathe([(0,0),(.024,0),(.026,.008),(.014,.02),(0,.02)],RU,14,c=(x*.42,y*.24,-.005)) for x in(-1,1) for y in(-1,1)]; [p.tube([(x*.40,-.22,.34),(x*.40,.22,.34)],.008,ST,8) for x in(-1,1)]
    p.box((.12,-.03,.716),(.44,.26,.006),'felt#46566a',.002,1)
    for i,(x,y,c,a) in enumerate([(-.02,-.05,'PLAIN_d1622a_.35_0',.6),(.13,.02,'PLAIN_3f7f86_.35_0',-.5),(.27,-.06,'PLAIN_e6e2d6_.35_0',2.4)]):
        p.lathe([(0,.004),(.030,.004),(.032,0),(.035,0),(.039,.008),(.042,.085),(.0415,.092),(.038,.092),(.036,.085),(.034,.014),(0,.012)],c,32,c=(x,y,.719)); p.tube([(x+.038*cos(a),y+.038*sin(a),.795),(x+.070*cos(a),y+.070*sin(a),.790),(x+.070*cos(a),y+.070*sin(a),.748),(x+.038*cos(a),y+.038*sin(a),.738)],.0048,c,10,smoothn=4); p.torus((x,y,.735),.0385,.0016,ST,32,6)
    p.lathe([(0,0),(.043,0),(.046,.006),(.046,.21),(.040,.235),(.030,.245),(.030,.262),(.036,.264),(.036,.305),(.030,.312),(0,.312)],ST,32,c=(.33,.13,.716)); p.cyl((.33,.13,.83),.0466,.10,'paint#c8501c',32); p.torus((.33,.13,.98),.037,.003,BK,28,6)
    # the lantern the place is called after
    c=(-.27,.02,.714); p.lathe([(0,0),(.075,0),(.080,.010),(.080,.045),(.070,.055),(0,.055)],DM,36,c=c); p.lathe([(0,.055),(.036,.055),(.038,.07),(.038,.205),(.030,.215),(0,.215)],'EMIT_bfe0ff_6',24,c=c); p.lathe([(.066,.058),(.070,.10),(.070,.18),(.062,.222)],'GLASS_lens',36,c=c,cap=False); p.lathe([(.074,.218),(.080,.224),(.070,.245),(.040,.262),(.036,.285),(.012,.295),(0,.295)],DM,36,c=c); [p.tube([(c[0]+.076*cos(a),c[1]+.076*sin(a),c[2]+.05),(c[0]+.078*cos(a),c[1]+.078*sin(a),c[2]+.225)],.0035,ST,8) for a in(.4,1.97,3.54,5.11)]; [p.torus((c[0],c[1],c[2]+z),.0775,.0025,ST,36,6) for z in(.11,.17)]; p.tube([(c[0]-.075,c[1],c[2]+.235),(c[0]-.07,c[1],c[2]+.36),(c[0],c[1],c[2]+.42),(c[0]+.07,c[1],c[2]+.36),(c[0]+.075,c[1],c[2]+.235)],.004,ST,8,smoothn=5); knob(p,(c[0]+.084,c[1],c[2]+.028),.011,.012,BR,'x',12)
    cap(p,-.20,.20,.708,.10,.030,[2,1,4,3],.7); p.colbox((0,0,.36),(.9,.55,.72)); p.build(36)
ALL=['nim3','echo','pin','table']; only=[a for a in ARGS if a in ALL] if 'ARGS' in globals() else [a for a in sys.argv[1:] if a in ALL]
for k in only or ALL: globals()[k]()
def solids():
    D={}
    for o,t,d in K_.ALLCOLS: D.setdefault(o.name,(o,[]))[1].append((t,d))
    for n,(o,L) in D.items():
        bm=bmesh.new(); [bmesh.ops.create_cube(bm,size=1,matrix=t@M.Diagonal((*d,1))) for t,d in L]; me=bpy.data.meshes.new('SOL_'+n[2:]); me.materials.append(mat('darkmetal')); bm.to_mesh(me); bm.free(); q=bpy.data.objects.new('SOL_'+n[2:],me); bpy.context.scene.collection.objects.link(q); q.location=o.location; q.hide_render=True
    K_.ALLCOLS.clear()
solids()
VIEW=dict(nim3=((-1.9,-2.7,1.6),(0,-.1,.75),36),echo=((-1.2,-2.6,1.5),(0,0,.85),38),pin=((-.5,-1.6,1.1),(0,0,.72),44),table=((-.6,-1.35,1.35),(0,0,.80),40))
if arg('shot'):
    SC=os.environ.get('SCR','/tmp')
    for k in only or ALL: e,t,l=VIEW[k]; x=X0[k]; render(f'{SC}/np_{k}.jpg',(x+e[0],e[1],e[2]),(x+t[0],t[1],t[2]),l,samples=20,res=(960,640))
if not arg('noexp') and not only: bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('SOL')],16,.5); export('niprops')
