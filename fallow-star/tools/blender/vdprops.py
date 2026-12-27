"""What stands about on Verdantis besides plants: the rover that stayed, plaques along the ways, soil cores, the table with pressed leaves, a balloon on a winch, the bed for the light experiment.
python vdprops.py [noexp] [shot NAME ...]"""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fieldkit import *
import fieldkit; K_=fieldkit.K_
LB='PLAIN_e8e2cf_.85_0'; FE='felt#3f5f3a'
def leafpts(k,L,W,n=22,r=None):
    """outline of a leaf lying along x: lance, saw, heart, oar"""
    U=[]; 
    for s in(1,-1):
        for i in range(n+1) if s>0 else range(n-1,0,-1):
            t=i/n; w={'lance':sin(pi*t**.8)**.9,'saw':sin(pi*t**.75)**.8*(1-.30*((i%2))),'heart':(sin(pi*min(1,t*.96+.04)**.55)),'oar':max(0,sin(pi*max(0,(t-.25)/.75)**.7)) if t>.25 else .06}[k]
            U.append((t*L-L/2,s*w*W/2))
    return U
def leafy(p,c,a,k,L,W,m,z=.0014,ribs=True):
    with p.at(c[0],c[1],c[2],rz=a):
        p.poly([(x,y,0) for x,y in leafpts(k,L,W)],m,z); 
        if ribs: p.box((0,0,z+.0006),(L*.94,W*.035+.0008,.0012),'PLAIN_8a9a5a_.7_0',0); [p.box((-L*.36+L*.10*i,s*W*.15*sin(pi*(i+1.2)/8.5),z+.0004),(W*.30*sin(pi*(i+1.2)/8.5)+.002,.0009,.0008),'PLAIN_7a8c52_.7_0',0,rot=(0,0,s*.75)) for i in range(7) for s in(-1,1)] if k!='oar' else None
def frond(p,c,a,L,m):
    with p.at(c[0],c[1],c[2],rz=a):
        p.box((0,0,.001),(L,.0022,.0016),'PLAIN_5a5a34_.7_0',0)
        for i in range(12):
            u=i/11; l=L*.34*(1-u)**.7+.006; [p.poly([(-L/2+L*u,s*.001,.0006),(-L/2+L*u+l*.30,s*l*.45,.0006),(-L/2+L*u+l*.62,s*l,.0006),(-L/2+L*u+l*.52,s*l*.40,.0006)][::s],m,.0012) for s in(-1,1)]
# ---------------------------------------------------------------- the rover that did not leave. It has sunk in on one side
def nim2():
    p=P_('nim2',5); T=M.Translation((0,0,-.115))@Euler((.085,-.115,0)).to_matrix().to_4x4(); r=random.Random(12)
    with p.at(0,0,-.115,rx=.085,ry=-.115):
        rover(p,'NIMBUS 2',wp='paint#a3ab98',gr='PLAIN_3a4341_.75_.2',arm=False,head=False)
        # the arm has been put down; its hand lies open
        A=[(.30,-.56,.80),(.46,-.80,.92),(.62,-1.02,.55),(.70,-1.20,.20)]; p.tube([A[0],A[1]],.024,'paint#b9632f',14); p.tube([A[1],A[2]],.021,'paint#b9632f',14); p.tube([A[2],A[3]],.017,DM,12); [p.cyl(c,.038,.075,BR,20,'x') for c in A[:3]]; [p.torus(c,.038,.005,BK,20,6,'x') for c in A[:3]]; cable(p,[(.26,-.52,.80),(.33,-.62,.99),(.47,-.80,.98),(.58,-.94,.76),(.66,-1.08,.42)],.007)
        p.lathe([(0,0),(.030,0),(.034,.02),(.026,.07),(0,.08)],GR,18,c=(.70,-1.20,.13)); [p.tube([(.70+.02*cos(a),-1.20+.02*sin(a),.135),(.70+.065*cos(a),-1.20+.065*sin(a),.120),(.70+.10*cos(a),-1.20+.10*sin(a),.085),(.70+.115*cos(a),-1.20+.115*sin(a),.045)],.0075,ST,8,smoothn=3) for a in(.4,2.5,4.6)]; [p.lathe([(0,-.012),(.010,-.010),(.012,0),(.008,.012),(0,.014)],RU,10,c=(.70+.115*cos(a),-1.20+.115*sin(a),.045)) for a in(.4,2.5,4.6)]
        # silt on the deck, a dish full of rain, a streak under every bolt
        def mud(cx,cy,R,h):
            k=[r.uniform(0,6) for _ in range(4)]
            def f(u,v): a=2*pi*u; q=R*sin(v*pi/2)*(1+.22*sin(a*2+k[0])+.12*sin(a*3+k[1])+.07*sin(a*7+k[2])); return (cx+q*cos(a),cy+q*sin(a)*1.3,.776+h*cos(v*pi/2)**1.3)
            p.grid(f,34,8,'soil#4a4a38',closed_u=True)
        mud(-.18,.30,.28,.045); mud(.22,.02,.22,.035); mud(.05,-.42,.18,.03); mud(-.05,.56,.20,.05)
        p.cyl((.26,.46,1.108),.232,.004,'PLAIN_0f1c1a_.04_0',30); p.box((-.10,-.56,.80),(.16,.12,.05),'PLAIN_d9dcd8_.6_0',.008,2); p.lathe([(0,0),(.016,0),(.018,.012),(.012,.022),(0,.024)],'EMIT_86e3c4_3',14,c=(-.10,-.56,.825))
        [p.box((s*.4315,-.5+.2*i,.70-.05),(.002,.010,.10+.05*((i*7)%3)),'PLAIN_5a4a34_.9_0',0) for s in(-1,1) for i in range(6)]
    p.colbox((0,0,.40),(1.35,1.7,1.0)); p.colbox((-.36,-.52,1.05),(.36,.24,.9)); p.build(36)
    c=T@V((-.26,-.52,1.445)); print('HEAD',[round(x,4) for x in c],'game',[round(c.x,4),round(c.z,4),round(-c.y,4)])
    h=Part('A_nhead',None,origin=(X0['nim2']+c.x,c.y,c.z)); W_='paint#a3ab98'
    h.cyl((0,0,-.012),.034,.03,BR,20); h.tube([(0,0,0),(0,-.012,.05)],.018,DM,12); h.box((0,-.03,.105),(.38,.17,.15),W_,.020,3); h.box((0,-.03,.188),(.42,.23,.012),'PLAIN_3a4341_.75_.2',.004,2)
    for q in(-1,1): h.lathe([(0,0),(.050,0),(.054,.012),(.054,.070),(.045,.072),(.043,.034),(0,.030)],BK,28,rot=(pi/2,0,0),c=(q*.092,-.106,.110)); h.lathe([(0,.033),(.040,.033),(.030,.045),(.014,.050),(0,.051)],'GLASS_lens',22,rot=(pi/2,0,0),c=(q*.092,-.106,.110)); h.torus((q*.092,-.160,.110),.036,.0032,'EMIT_86e3c4_2',28,8,'y'); h.lathe([(0,.0),(.012,.0),(.010,.006),(0,.008)],'PLAIN_0a1512_.1_0',14,rot=(pi/2,0,0),c=(q*.092,-.150,.110)); h.torus((q*.092,-.178,.110),.050,.004,ST,28,6,'y')
    h.box((0,-.118,.070),(.07,.012,.020),BK,.003,2); [h.box((-.024+.012*i,-.1255,.070),(.006,.003,.012),ST,0) for i in range(5)]; h.tube([(.17,.02,.19),(.185,.03,.36)],.0035,ST,6); h.lathe([(0,0),(.008,.002),(.008,.012),(0,.014)],OR,10,c=(.185,.03,.36))
    def cap(u,v): a=2*pi*u; q=.17*sin(v*pi/2)*(1+.16*sin(a*2+.7)+.12*sin(a*3)+.05*sin(a*9)); return (-.05+q*cos(a)*1.05,-.01+q*sin(a)*.62,.193+.055*cos(v*pi/2)**.8+.006*sin(a*11)*sin(v*pi))
    h.grid(cap,40,9,FE,closed_u=True); [h.tube([(-.05+x,y,.235),(-.05+x*1.2,y*1.2,.27+z),(-.05+x*1.6+.01,y*1.5,.285+z)],.0022,'PLAIN_7f9a4a_.8_0',5,smoothn=2) for x,y,z in [(r.uniform(-.12,.12),r.uniform(-.06,.06),r.uniform(-.02,.03)) for _ in range(26)]]; h.build(40)
# ---------------------------------------------------------------- a plaque on a post, with a dial that says what one is looking at
def sign():
    p=P_('sign',3); foot(p,(0,.06,-.02),.13,.12); p.tube([(0,.06,-.02),(0,.06,.92)],.027,'paint#c9ccc2',18); [p.torus((0,.06,z),.030,.006,BK,22,6) for z in(.16,.55)]; p.cyl((0,.06,.30),.0276,.10,OR,18)
    with p.at(0,.0,1.0,rx=.80):
        p.box((0,0,0),(.70,.50,.022),GR,.010,3); p.box((0,0,.013),(.68,.48,.008),YE,.006,2); p.box((0,0,.0185),(.635,.435,.004),'SCR_sign',0,uvr=(0,0,1,1),face='+z'); [bolt(p,(x*.328,y*.228,.018),.009,'z',ST) for x in(-1,1) for y in(-1,1)]; [p.box((x*.22,0,-.020),(.045,.40,.022),DM,.004,1) for x in(-1,1)]; p.tube([(-.35,.250,-.01),(-.35,.36,.10),(.35,.36,.10),(.35,.250,-.01)],.010,DM,8); p.box((0,.345,.115),(.74,.16,.008),'PLAIN_3a4341_.6_.2',.003,2,rot=(.35,0,0)); p.box((0,.290,.085),(.40,.016,.010),'EMIT_ffdcae_3',.003,1); [p.box((-.255+.17*i,.345,.122),(.155,.13,.004),'solar',0,rot=(.35,0,0),tile=.4) for i in range(4)]
    p.box((0,.06,.90),(.10,.08,.10),DM,.010,2); knob(p,(.062,.06,.90),.020,.022,BK,'x')
    # the dial stands on the back of the hood
    p.tube([(0,.06,.92),(0,.17,1.10),(0,.24,1.34),(0,.24,1.38)],.014,DM,10); p.cyl((0,.24,1.395),.105,.016,BR,40,bev=.003); p.cyl((0,.24,1.4055),.094,.003,BK,40); [p.box((.085*sin(2*pi*i/32),.24+.085*cos(2*pi*i/32),1.408),(.0025 if i%4 else .005,.013 if i%4 else .022,.002),'PLAIN_f4f0e0_.5_0',0,rot=(0,0,-2*pi*i/32)) for i in range(32)]; p.poly([(0,.082,0),(-.013,-.02,0),(0,-.008,0),(.013,-.02,0)],OR,.004) if False else None
    with p.at(0,.24,1.410): p.poly([(0,-.080,0),(.014,.024,0),(0,.010,0),(-.014,.024,0)],OR,.004); p.cyl((0,0,.004),.010,.010,BR,14)
    p.colbox((0,.03,.62),(.66,.34,1.24)); p.build(36)
# ---------------------------------------------------------------- four clear tubes for what comes out of the ground
def tubes():
    p=P_('tubes',4); [foot(p,(x,y,-.02),.08,.10) for x in(-.52,.52) for y in(-.17,.17)]; [p.tube([(x,y,.05),(x,y*.62,1.36)],.018,YE,12) for x in(-.52,.52) for y in(-.17,.17)]; p.box((0,0,.17),(1.10,.32,.030),DM,.008,2); p.box((0,0,1.30),(1.10,.24,.026),DM,.008,2); p.box((0,0,1.365),(1.12,.05,.03),YE,.008,2); [p.tube([(x,-.17,.36),(x,.17,.36)],.009,DM,8) for x in(-.52,.52)]
    for i in range(4):
        x=-.36+.24*i; p.lathe([(.052,.185),(.052,1.30)],'GLASS_visor',32,c=(x,0,0),cap=False); [p.torus((x,0,z),.055,.0065,OR if z<.3 else BK,30,8) for z in(.20,.74,1.28)]; p.lathe([(0,0),(.056,0),(.058,.012),(.034,.030),(.030,.055),(0,.055)],BK,28,c=(x,0,1.313)); p.torus((x,0,1.385),.020,.004,ST,16,6,'x'); [p.box((x+.0575,-.0,.24+.05*k),(.002,.010 if k%4 else .02,.0022),'PLAIN_f4f0e0_.6_0',0) for k in range(20)]; p.box((x,-.163,.170),(.17,.004,.050),LB,.001,1); p.box((x,-.1655,.170),(.16,.002,.044),f'DECAL_{["MUD","MOSS","ROOTS","SPORES"][i]}^',0,uvr=(0,0,1,1),face='-y')
    p.colbox((0,0,.7),(1.1,.36,1.4)); p.build(36); r=random.Random(5)
    LY=[[(.30,'sand#7c878c'),(.22,'dirt#4a5254'),(.16,'sand#6a7562'),(.18,'gravel#a4b0b4')],[(.07,'felt#6a9a58'),(.12,'coir#c49a68'),(.34,'dirt#a07c54'),(.20,'sand#66727a')],[(.05,'felt#8a8a4c'),(.42,'coir#b8845a'),(.20,'dirt#94704a'),(.12,'sand#98a4aa')],[(.09,'felt#e8e070'),(.07,'felt#fbf6c4'),(.26,'coir#9a8a64'),(.24,'dirt#6a6054')]]
    for i,L in enumerate(LY):
        q=Part(f'A_core{i}',None,origin=(X0['tubes']-.36+.24*i,0,.20)); z=sum(h for h,_ in L); ph=[r.uniform(0,6) for _ in range(6)]; Zs=[z]; 
        for h,_ in L: Zs.append(Zs[-1]-h)
        wv=lambda k,a:0 if k==len(L) else (.010*sin(a*2+ph[k])+.006*sin(a*5+ph[k+1]))*(1 if k else .4)
        for k,(h,m) in enumerate(L):
            def f(u,v,k=k): a=2*pi*u; z1=Zs[k]+wv(k,a); z0=Zs[k+1]+wv(k+1,a); R=.0465*(1-.04*abs(sin(a*7+v*9+ph[k]))); return (R*cos(a),R*sin(a),z0+(z1-z0)*v)
            q.grid(f,30,max(3,int(h/.03)),m,closed_u=True,tile=.35); 
        q.grid(lambda u,v:(.0465*v*cos(2*pi*u),.0465*v*sin(2*pi*u),Zs[0]+wv(0,2*pi*u)*v+.006*(1-v)),30,4,L[0][1],closed_u=True,tile=.3)
        for _ in range(16 if i in(1,2) else 6): a=r.uniform(0,6.28); zz=r.uniform(.25,z-.05); q.tube([(.047*cos(a),.047*sin(a),zz),(.0485*cos(a+.3),.0485*sin(a+.3),zz-.05),(.047*cos(a+.35),.047*sin(a+.35),zz-.12)],.0016,'PLAIN_c9b98a_.8_0',5,smoothn=3)
        for _ in range(9): a=r.uniform(0,6.28); zz=r.uniform(.02,.2); q.lathe([(0,-.006),(.006,-.003),(.007,.002),(0,.007)],'PLAIN_7d8488_.6_0',7,c=(.044*cos(a),.044*sin(a),zz))
        q.build(40)
# ---------------------------------------------------------------- the table where leaves are pressed and looked at
def herb():
    p=P_('herb',4); W,D,H=1.62,.74,.86; [p.tube([(s*(W/2-.12)+k*.20,-D/2+.06,.0),(s*(W/2-.12)-k*.20,D/2-.06,H-.03)],.016,DM,10) for s in(-1,1) for k in(-1,1)]; [p.tube([(s*(W/2-.12),y,H-.04),(s*(W/2-.12)+.001,-y,H-.04)],.016,DM,10) for s in(-1,1) for y in(-D/2+.04,)]; p.box((0,0,H-.012),(W,D,.026),'wood#b59a70',.006,2); [p.box((0,s*D/2,H-.012),(W+.02,.016,.036),YE,.004,2) for s in(-1,1)]; [p.box((s*W/2,0,H-.012),(.016,D,.036),YE,.004,2) for s in(-1,1)]; [p.lathe([(0,0),(.034,0),(.034,.012),(.018,.02),(0,.02)],RU,16,c=(s*(W/2-.12)+k*.20,-D/2+.06,-.004)) for s in(-1,1) for k in(-1,1)]; z=H+.0015
    G=['PLAIN_3f5f3a_.8_0','PLAIN_2f6a5c_.8_0','PLAIN_7a7a34_.8_0','PLAIN_4a6a72_.8_0','PLAIN_8a5a34_.8_0','PLAIN_5a7a3a_.8_0']
    for i,(x,y,a) in enumerate([(-.62,.10,.04),(-.33,.12,-.03),(-.04,.10,.02),(-.60,-.20,-.05)]): 
        with p.at(x,y,z,rz=a): p.box((0,0,.0008),(.25,.34 if i<3 else .19,.0016),LB,0); p.box((.06,-.145 if i<3 else -.075,.0020),(.10,.022,.0006),'PLAIN_cfc6a8_.9_0',0); [p.box((.045+.0*k,-.140-.007*k if i<3 else -.070-.006*k,.0025),(.06-.02*k,.0016,.0004),'PLAIN_2a2f38_.8_0',0) for k in range(2)]
    c=z+.0020; leafy(p,(-.64,.13,c),1.35,'lance',.27,.06,G[0]); leafy(p,(-.57,.10,c),1.75,'lance',.19,.045,G[5]); frond(p,(-.33,.14,c),1.62,.26,G[1]); leafy(p,(-.05,.14,c),1.5,'saw',.24,.09,G[2]); leafy(p,(-.60,-.19,c),.1,'heart',.15,.13,G[3]); leafy(p,(.0,-.0,c),.9,'oar',.12,.035,G[4])
    p.box((-.33,.11,z+.0085),(.88,.40,.004),'GLASS_visor',0); [p.lathe([(0,0),(.018,0),(.020,.004),(.020,.014),(.010,.020),(.008,.030),(.013,.038),(0,.042)],BR,18,c=(-.33+sx*.41,.11+sy*.17,z+.0105)) for sx in(-1,1) for sy in(-1,1)]
    # the press: two boards, blotters between, four wing nuts
    with p.at(.50,.10,z,rz=.06):
        p.box((0,0,.012),(.36,.27,.020),'wood#8a6a48',.004,2); [p.box((.002*((i*5)%3-1),.002*((i*7)%3-1),.026+.0065*i),(.32,.235,.0056),['PLAIN_ded6be_.95_0','PLAIN_c9bd9c_.95_0','cloth#8a8f86'][i%3],.001,1) for i in range(11)]; p.box((0,0,.110),(.36,.27,.020),'wood#8a6a48',.004,2)
        for sx in(-1,1):
            for sy in(-1,1): p.cyl((sx*.160,sy*.115,.075),.0055,.150,ST,10); p.cyl((sx*.160,sy*.115,.124),.014,.006,ST,6); p.box((sx*.160,sy*.115,.140),(.046,.007,.016),BR,.003,2,rot=(0,0,.5*sx+sy)); 
        leafy(p,(-.18,.02,.075),.0,'lance',.09,.05,G[0],.0014,False); leafy(p,(.03,-.142,.055),1.57,'saw',.08,.05,G[2],.0014,False)
    # jars, notebook, pen, tweezers, hand lens
    p.box((.44,-.235,z+.012),(.50,.10,.024),'wood#6a5038',.004,2)
    for i in range(7): x=.23+.07*i; p.lathe([(0,.004),(.024,.004),(.026,.010),(.026,.075),(.017,.088),(.017,.098)],'GLASS_visor',18,c=(x,-.235,z+.018),cap=False); p.lathe([(0,.007),(.0232,.010),(.0232,.03+.006*((i*5)%5)),(0,.03+.006*((i*5)%5))],['PLAIN_4fae9a_.15_0','PLAIN_c6cf52_.15_0','PLAIN_8a3a3a_.15_0','PLAIN_3d8f8c_.15_0','PLAIN_b97a2a_.15_0','PLAIN_5a7a3a_.15_0','PLAIN_d8e8e0_.1_0'][i],16,c=(x,-.235,z+.018)); p.lathe([(0,.096),(.019,.096),(.019,.112),(0,.114)],[BK,OR][i%3==1],16,c=(x,-.235,z+.018)); p.box((x,-.2615,z+.055),(.028,.0006,.020),LB,0)
    with p.at(-.20,-.215,z,rz=-.10):
        [p.grid(lambda u,v,s=s:(s*u*.135,-.095+.19*v,.004+.012*sin(min(1,u*1.12)*pi)**.7*(1-.25*u)),14,3,LB,flip=s<0) for s in(-1,1)]; p.box((0,0,.002),(.285,.200,.004),'leather#3a2a22',.002,1); [p.box((s*(.030+.045*((i*3)%2)*.3+.03),-.070+.016*i,.0165-.0),(.080-.014*((i*5)%3),.0016,.0006),'PLAIN_2a2f38_.8_0',0) for s in(-1,1) for i in range(9)]
        p.cyl((.03,-.03,.024),.0042,.14,'PLAIN_1c2b4a_.3_0',12,'x'); p.cyl((.105,-.03,.024),.0043,.018,BR,12,'x')
    for s in(-1,1): p.tube([(.02,-.30,z+.004),(.07,-.30+s*.006,z+.006),(.13,-.30+s*.001,z+.004)],.0022,ST,6,smoothn=3)
    # a lens on an arm, with a ring of light
    p.lathe([(0,0),(.055,0),(.058,.010),(.030,.026),(.014,.05),(0,.05)],DM,28,c=(.10,.29,z)); p.tube([(.10,.29,z+.04),(.12,.30,z+.32)],.009,DM,10); p.cyl((.12,.30,z+.32),.016,.034,BR,16,'x'); p.tube([(.12,.30,z+.32),(-.12,.16,z+.36)],.008,DM,10); p.cyl((-.12,.16,z+.36),.014,.03,BR,16,'x'); p.tube([(-.12,.16,z+.36),(-.17,.13,z+.30)],.006,DM,8)
    with p.at(-.21,.10,z+.275,rx=-.12,ry=.10): p.torus((0,0,0),.078,.011,WP,40,10); p.torus((0,0,-.010),.074,.004,'EMIT_fff0d0_5',40,8); p.lathe([(0,.010),(.040,.0075),(.072,0),(.040,-.0075),(0,-.010)],'GLASS_lens',36)
    p.box((0,-D/2-.010,H-.012),(.50,.002,.030),'DECAL_LEAVES. WASH YOUR GLOVES^',0,uvr=(0,0,1,1),face='-y'); p.box((.46,.05,.30),(.50,.44,.34),YE,.016,3); [p.box((.46+x,.05,.30),(.04,.452,.352),DM,.006,2) for x in(-.16,.16)]; p.box((.46,-.176,.33),(.24,.003,.07),'DECAL_PAPER^',0,uvr=(0,0,1,1),face='-y'); p.tube([(.46,.05,.13),(.46,.05,.0)],.01,DM,8)
    p.colbox((0,0,H/2),(W,D,H+.02)); p.build(36)
# ---------------------------------------------------------------- a balloon that goes up through the mist on a line, and is wound in again
def sonde():
    p=P_('sonde',6); [p.tube([(sx*.62,sy*.62,.06),(sx*.40,sy*.40,.30),(-sx*.0+sx*.40,sy*.40,.34)],.024,YE,12) for sx in(-1,1) for sy in(-1,1)]; [foot(p,(sx*.62,sy*.62,-.03),.12,.10) for sx in(-1,1) for sy in(-1,1)]; [p.box((0,s*.40,.34),(.86,.05,.05),YE,.008,2) for s in(-1,1)]; [p.box((s*.40,0,.34),(.05,.80,.05),YE,.008,2) for s in(-1,1)]
    # drum plates, motor, crank, brake
    [p.lathe([(0,-.008),(.045,-.008),(.045,.008),(0,.008)],BR,24,'x',c=(s*.235,0,.56)) for s in(-1,1)]; [p.poly([(s*.27,-.16,.34),(s*.27,.16,.34),(s*.27,.055,.64),(s*.27,-.055,.64)],DM,.014,'x') if False else p.box((s*.27,0,.47),(.016,.24,.34),DM,.006,2) for s in(-1,1)]; p.box((.40,.02,.52),(.20,.20,.22),GR,.018,3); [p.box((.40,-.082,.44+.028*i),(.16,.006,.010),BK,.002,1) for i in range(6)]; p.cyl((.31,0,.56),.030,.06,BR,20,'x'); cable(p,[(.46,.12,.50),(.50,.30,.38),(.42,.52,.10),(.8,.9,.015)],.009)
    p.tube([(-.30,0,.56),(-.34,0,.56),(-.34,-.12,.60),(-.42,-.12,.60)],.010,ST,10); knob(p,(-.45,-.12,.60),.017,.07,OR,'x'); p.torus((-.262,0,.56),.10,.010,OR,36,8,'x',.5,4.2)
    # the arm with the wheel the line runs over; three padded forks the balloon rests in
    p.tube([(0,-.40,.36),(0,-.34,.74),(0,-.10,.92)],.018,DM,12,smoothn=4); p.torus((0,-.055,.92),.038,.008,BR,30,8,'x'); p.cyl((0,-.055,.92),.012,.05,ST,14,'x'); p.torus((0,0,.965),.030,.006,ST,24,8)
    for i in range(3):
        a=2*pi*i/3+pi/6; f=lambda R,z:(R*cos(a),R*sin(a),z); p.tube([f(.40,.36),f(.66,.74),f(.74,1.12),f(.62,1.42)],.017,WP,12,smoothn=5); p.lathe([(0,-.06),(.030,-.055),(.036,0),(.030,.055),(0,.06)],'felt#7c4a34',18,rot=(0,1.0,a) if False else None,c=f(.61,1.43)); p.cyl(f(.40,.36),.03,.05,BR,16)
    # gas in two bottles, a hose, a gauge
    for i in range(2): c=(-.62,.18+.27*i,.0); p.lathe([(0,.03),(.095,.03),(.108,.05),(.110,.10),(.110,.86),(.082,.96),(.032,1.0),(.028,1.06),(0,1.06)],['PLAIN_c7a13a_.42_.2','PLAIN_2f7f78_.42_.2'][i],28,c=c); p.torus((c[0],c[1],.62),.113,.007,BK,28,6); knob(p,(c[0],c[1],1.09),.030,.026); p.box((c[0]-.111,c[1],.42),(.003,.10,.22),LB,0) 
    p.box((-.62,.315,.045),(.30,.60,.05),DM,.01,2); p.tube([(-.62,.18,1.04),(-.62,.10,1.10),(-.50,.0,.98),(-.30,-.10,.62),(-.06,-.06,.80),(0,.0,.95)],.010,'rubber#7a2f22',10,smoothn=6); p.cyl((-.62,.05,1.10),.036,.022,WP,26,'y'); p.cyl((-.62,.038,1.10),.030,.003,LB,26,'y'); p.box((-.62,.036,1.112),(.003,.002,.022),OR,0,rot=(0,.5,0))
    p.tube([(.40,-.42,.36),(.40,-.44,.92)],.014,DM,10); vis(p,(.40,-.47,1.02),.30,.24,'SCR_sonde',WH,.06); p.box((.40,-.506,.875),(.26,.03,.04),GR,.006,2); p.cyl((.33,-.524,.875),.013,.012,OR,16,'y'); p.cyl((.40,-.524,.875),.010,.010,ST,16,'y'); p.box((0,-.428,.34),(.40,.003,.044),'DECAL_KEEP CLEAR OF THE LINE^',0,uvr=(0,0,1,1),face='-y')
    p.colbox((0,0,.35),(1.0,1.0,.75)); p.colbox((-.62,.31,.55),(.24,.52,1.1)); p.colbox((.40,-.47,.75),(.3,.14,.75)); p.build(36); x0=X0['sonde']
    d=Part('A_reel',None,origin=(x0,0,.56)); d.cyl((0,0,0),.062,.44,DM,28,'x'); [d.lathe([(0,-.006),(.155,-.006),(.160,0),(.155,.006),(0,.006)],ST,40,'x',c=(s*.215,0,0)) for s in(-1,1)]; [d.torus((-.20+.0105*i,0,0),.118,.0062,'PLAIN_e8e2cf_.7_0',36,6,'x') for i in range(39)]; [d.cyl((s*.222,.10*cos(a),.10*sin(a)),.022,.004,BK,16,'x') for s in(-1,1) for a in [2*pi*i/5 for i in range(5)]]; d.build(36)
    b=Part('A_ball',None,origin=(x0,0,2.02)); R=.74
    def f(u,v):
        a=2*pi*u; e=-pi/2+pi*v; q=cos(e); z=sin(e); pear=1+.10*max(0,-z)**2*0; s=1-.012*abs(sin(a*6))**.35*q; n=.16*max(0,-z-.72)/.28; return (R*q*s*cos(a)*(1-.35*n),R*q*s*sin(a)*(1-.35*n),R*z*(1.04 if z>0 else 1.12)-.05*n)
    b.grid(f,72,34,'PLAIN_ece8dc_.32_0',closed_u=True,mfn=lambda u,v:'PLAIN_d1622a_.34_0' if .47<v<.56 or v<.045 else 'PLAIN_ece8dc_.32_0'); b.lathe([(.05,0),(.034,-.04),(.030,-.10),(.036,-.14),(0,-.14)],BK,20,c=(0,0,-R*1.10)); b.torus((0,0,-R*1.10-.05),.036,.006,OR,22,6); [b.tube([(R*.72*cos(a),R*.72*sin(a),-R*.74),(.03*cos(a),.03*sin(a),-R*1.12-.10)],.0022,LB,5) for a in [2*pi*i/6 for i in range(6)]]; b.lathe([(0,0),(.03,0),(.026,.03),(0,.036)],'EMIT_ff7a4a_6',16,c=(0,0,R*1.035)); b.build(40)
    k=Part('A_box',None,origin=(x0+1.6,0,.5)); k.box((0,0,0),(.13,.13,.17),WP,.012,3); k.box((0,0,.0),(.136,.136,.03),OR,.006,2); [k.tube([(.05*cos(a),.05*sin(a),.085),(0,0,.24)],.002,LB,5) for a in(.8,2.36,3.93,5.5)]; k.tube([(.06,0,.02),(.24,0,.03)],.004,ST,8); k.lathe([(0,0),(.012,.004),(.014,.03),(0,.05)],'PLAIN_f4f0e0_.3_0',12,c=(.24,0,.03)); k.tube([(-.06,0,-.02),(-.20,0,-.05)],.004,ST,8); [k.cyl((-.20,0,-.05+.012*i),.022,.004,WH,18) for i in range(4)]; k.lathe([(0,0),(.020,0),(.018,-.02),(0,-.028)],'EMIT_ffd58a_6',16,c=(0,0,-.085)); k.tube([(0,0,-.10),(0,0,-.13)],.004,ST,8); k.build(40)
# ---------------------------------------------------------------- six kinds of plant in a tray, an eye that looks at them one after another
def fbed():
    p=P_('fbed',4); L,W=1.92,.62; z=.42; [p.tube([(sx*(L/2-.1),sy*(W/2-.05),-.02),(sx*(L/2-.1),sy*(W/2-.05),z)],.018,DM,12) for sx in(-1,1) for sy in(-1,1)]; [foot(p,(sx*(L/2-.1),sy*(W/2-.05),-.03),.08,.08) for sx in(-1,1) for sy in(-1,1)]; p.box((0,0,z-.01),(L,W,.03),DM,.006,2); [p.box((0,s*W/2,z+.05),(L+.03,.018,.13),YE,.006,2) for s in(-1,1)]; [p.box((s*L/2,0,z+.05),(.018,W,.13),YE,.006,2) for s in(-1,1)]; [p.box((-L/2+L/6*i,0,z+.05),(.010,W-.02,.11),DM,.003,1) for i in range(1,6)]
    for i in range(6):
        x=-L/2+L/6*(i+.5); p.grid(lambda u,v:(x+(u-.5)*(L/6-.014),(v-.5)*(W-.02),z+.066+.014*sin(u*9+i)*sin(v*11+i*2)+.006*sin(u*31)*sin(v*27)),12,18,'soil#3a3026',tile=.5); p.box((x,-W/2-.0105,z+.05),(.10,.003,.07),LB,.001,1); p.box((x,-W/2-.0125,z+.05),(.09,.002,.062),f'DECAL_{"ABCDEF"[i]}^',0,uvr=(0,0,1,1),face='-y')
    # black cloth on a frame behind it; a rail along the top
    p.tube([(-L/2-.02,W/2+.03,.0),(-L/2-.02,W/2+.03,1.34),(L/2+.02,W/2+.03,1.34),(L/2+.02,W/2+.03,.0)],.016,DM,12); p.grid(lambda u,v:(-L/2+L*u,W/2+.03+.012*sin(u*40)*(1-v)**.7,.50+.82*v),80,6,'felt#121416',tile=.6); p.grid(lambda u,v:(-L/2+L*u,W/2+.036+.012*sin(u*40)*(1-v)**.7,.50+.82*v),80,6,'felt#121416',tile=.6,flip=True); [p.torus((-L/2+.06+(L-.12)*i/12,W/2+.03,1.33),.020,.003,BR,14,5,'x') for i in range(13)]
    p.box((0,.20,1.22),(L+.04,.030,.040),ST,.004,2); [p.box((s*(L/2+.02),.26,1.22),(.03,.16,.06),DM,.006,2) for s in(-1,1)]; [p.box((-L/2+L*i/32,.183,1.226),(.002 if i%4 else .003,.002,.014 if i%4 else .024),BK,0) for i in range(33)]
    p.colbox((0,0,.30),(L,W,.60)); p.colbox((0,W/2+.03,.7),(L,.06,1.4)); p.build(36)
    e=Part('A_eye',None,origin=(X0['fbed'],.20,1.22)); e.box((0,-.005,0),(.09,.070,.075),GR,.010,3); e.box((0,-.040,.0),(.05,.004,.03),BK,.002,1); e.cyl((0,-.043,.004),.006,.003,'EMIT_86e3c4_4',12,'y'); e.tube([(0,-.02,-.03),(0,-.07,-.12)],.012,DM,10); e.lathe([(0,0),(.026,0),(.030,.01),(.030,.10),(.024,.112),(.022,.10),(0,.098)],WP,24,rot=(pi-.35,0,0),c=(0,-.06,-.09)); e.torus((0,-.076,-.135),.0305,.004,OR,24,6,rot=(-.35,0,0)); cable(e,[(.03,.02,.02),(.10,.05,.07),(.22,.04,.05)],.005); e.build(40)
ALL=dict(nim2=nim2,sign=sign,tubes=tubes,herb=herb,sonde=sonde,fbed=fbed)
only=[a for a in sys.argv[1:] if a in ALL]
for k,f in ALL.items():
    if not only or k in only: f()
def solids():
    D={}
    for o,t,d in K_.ALLCOLS: D.setdefault(o.name,(o,[]))[1].append((t,d))
    for n,(o,L) in D.items():
        bm=bmesh.new(); [bmesh.ops.create_cube(bm,size=1,matrix=t@M.Diagonal((*d,1))) for t,d in L]; me=bpy.data.meshes.new('SOL_'+n[2:]); me.materials.append(mat('darkmetal')); bm.to_mesh(me); bm.free(); q=bpy.data.objects.new('SOL_'+n[2:],me); bpy.context.scene.collection.objects.link(q); q.location=o.location; q.hide_render=True
    K_.ALLCOLS.clear()
solids()
VIEW=dict(nim2=((-2.3,-3.0,1.9),(0,-.1,.7),36),sign=((-.7,-1.6,1.7),(0,.05,.85),42),tubes=((-.9,-1.9,1.3),(0,0,.75),42),herb=((-.9,-1.5,1.75),(0,0,.86),40),sonde=((-2.4,-4.2,2.2),(.1,0,1.25),40),fbed=((-1.1,-2.4,1.6),(0,0,.75),40))
if arg('shot'):
    os.makedirs(SCR,exist_ok=True) if 'SCR' in globals() else None; SC=os.environ.get('SCR','/tmp')
    for k in only or ALL: e,t,l=VIEW[k]; x=X0[k]; render(f'{SC}/vd_{k}.jpg',(x+e[0],e[1],e[2]),(x+t[0],t[1],t[2]),l,samples=20,res=(960,640))
if not arg('noexp') and not only: bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('SOL')],16,.5); export('vdprops')
