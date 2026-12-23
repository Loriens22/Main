"""Shared spacecraft components: lofted hulls, docking ring, engine bells, RCS quads, couches, instrument dashes."""
from props import *
from scipy.interpolate import PchipInterpolator
import math
def loft(tab):
    """tab rows: y, half-width, top, bottom, exponent. returns sec(y)->(w,t,b,e)"""
    T=np.array(sorted(tab)); fs=[PchipInterpolator(T[:,0],T[:,i]) for i in range(1,T.shape[1])]; return lambda y:tuple(float(f(y)) for f in fs)
def pt(sec,y,a,off=0.):
    w,t,b,e=sec(y); c,s=math.cos(a),math.sin(a); x=(w-off)*math.copysign(abs(c)**e,c); z=((t if s>0 else b)-off)*math.copysign(abs(s)**e,s); return(x,y,z)
def bell(p,c,r,l,axis='y',s=-1,m='darkmetal',inner='rustmetal',ribs=5):
    """engine bell opening toward s*axis"""
    pr=[(r*.36,0),(r*.30,l*.10),(r*.34,l*.18),(r*.55,l*.38),(r*.76,l*.62),(r*.92,l*.85),(r,l)]; rot={('y',-1):(pi/2,0,0),('y',1):(-pi/2,0,0),('z',-1):(pi,0,0),('z',1):(0,0,0)}[(axis,s)]
    p.lathe(pr,m,28,c=c,rot=rot,cap=False); p.lathe([(a-.012*(1+r),h) for a,h in pr][::-1],inner,28,c=c,rot=rot,cap=False); p.lathe([(0,l*.10),(r*.3,l*.11)],'EMIT_ff9a4a_.6',20,c=c,rot=rot)
    with p.at(*c,*rot): [p.torus((0,0,l*(.4+.13*i)),r*(.58+.092*i),.014*(1+r),'steel',28,6) for i in range(ribs)]; p.torus((0,0,l),r*.995,.018*(1+r),'steel',30,6); p.cyl((0,0,-.12*l),r*.42,l*.3,'steel',20,bev=.02); [p.tube([(r*.4*math.cos(a),r*.4*math.sin(a),0),(r*.62*math.cos(a),r*.62*math.sin(a),l*.2),(r*.6*math.cos(a+.2),r*.6*math.sin(a+.2),l*.42)],.02*(1+r),'PLAIN_b0713a_.3_1',8,smoothn=4) for a in(0,1.57,3.14,4.71)]
def rcs(p,c,rot=(0,0,0),s=1,m='hull#cfcabb',dirs=('x+','x-','y+','y-')):
    with p.at(*c,*rot,sc=s):
        p.box((0,0,.05),(.34,.34,.12),m,.03,2)
        for d in dirs: q={'x+':(0,pi/2,0),'x-':(0,-pi/2,0),'y+':(-pi/2,0,0),'y-':(pi/2,0,0),'z+':(0,0,0)}[d]; v={'x+':(.13,0,.1),'x-':(-.13,0,.1),'y+':(0,.13,.1),'y-':(0,-.13,.1),'z+':(0,0,.08)}[d]; p.lathe([(.025,0),(.03,.03),(.06,.13)],'darkmetal',14,c=v,rot=q,cap=False); p.lathe([(.05,.13),(.02,.02),(0,.02)],'PLAIN_0b0b0c_.8_0',14,c=v,rot=q,cap=False)
def dockring(p,c,rot=(0,0,0),r=.62,act=True,m='steel'):
    """androgynous capture ring, axis +Z after rot"""
    with p.at(*c,*rot):
        p.lathe([(r-.1,-.12),(r+.12,-.12),(r+.12,.0),(r+.07,.03),(r-.02,.03),(r-.02,-.02),(r-.1,-.02)],m,40,cap=False); p.torus((0,0,.035),r+.03,.014,'rubber',40,6); p.torus((0,0,.035),r+.075,.01,'rubber',40,6)
        for i in range(12): a=i*pi/6; p.box((math.cos(a)*(r+.095),math.sin(a)*(r+.095),.0),(.05,.07,.07),'darkmetal',.01,2,rot=(0,0,a))
        if act:
            for i in range(3):
                a=i*2*pi/3+.5; 
                with p.at(math.cos(a)*(r-.03),math.sin(a)*(r-.03),.03,rz=a+pi/2): p.poly([(-.2,0),(.2,0),(.12,.2),(-.12,.2)],'paint#c7a02c',.025,'y',.006)
            p.torus((0,0,.07),r-.06,.016,m,36,6)
            for i in range(6): a=i*pi/3; p.tube([(math.cos(a)*(r-.06),math.sin(a)*(r-.06),-.1),(math.cos(a+.25)*(r-.06),math.sin(a+.25)*(r-.06),.07)],.012,'steel',6)
def holed(p,z,x,y0,y1,c,r,m,up,b=1.0):
    """flat panel at height z, |x| wide, from y0 to y1, with a round opening of radius r at (0,c). Texture runs on across the pieces"""
    t=TILE.get(m.split('#')[0],1.0); to=lambda q:(q[0],q[1],q[2]+(5 if up else -5))
    def put(f,nu,nv):
        with p.look(to): p.grid(f,nu,nv,m,smooth=False,uvfn=lambda u,v:(f(u,v)[0]/t,f(u,v)[1]/t))
    P=[(x,-b),(x,b),(-x,b),(-x,-b)]
    def edge(u):
        k=min(3.9999,u*4); i=int(k); k-=i; a,d=P[i],P[(i+1)%4]; return (a[0]+(d[0]-a[0])*k,a[1]+(d[1]-a[1])*k)
    def f(u,v): e=edge(u%1.0); L=math.hypot(*e); k=(r/L)*(1-v)+v; return (e[0]*k,c+e[1]*k,z)
    put(f,64,4); put(lambda u,v:(-x+2*x*u,y0+(c-b-y0)*v,z),6,max(1,round((c-b-y0)/.5))); put(lambda u,v:(-x+2*x*u,c+b+(y1-c-b)*v,z),6,max(1,round((y1-c-b)/.5)))
def bore(p,ax,c,r,a,b,m,n=36,k=8):
    """lining of a round passage from a to b along an axis, seen from within"""
    f={'y':lambda q,s:(c[0]+r*math.cos(q),s,c[1]+r*math.sin(q)),'z':lambda q,s:(c[0]+r*math.cos(q),c[1]+r*math.sin(q),s)}[ax]
    with p.look((lambda q:(c[0],q[1],c[1])) if ax=='y' else (lambda q:(c[0],c[1],q[2]))): p.grid(lambda u,v:f(u*2*pi,a+(b-a)*v),n,k,m if isinstance(m,str) else None,closed_u=True,mfn=None if isinstance(m,str) else m)
def hatchgear(n,ax,c,so,r=.17,rd=.45,nd=8):
    """handwheel and dog ring of a hatch, two parts that turn about axis ax. so = side the user stands on"""
    P={'x':lambda q,b,o:(o,q*math.cos(b),q*math.sin(b)),'y':lambda q,b,o:(q*math.cos(b),o,q*math.sin(b)),'z':lambda q,b,o:(q*math.cos(b),q*math.sin(b),o)}[ax]; O=lambda d:tuple(V(c)+V(P(0,0,so*d)))
    k=Part('A_hcam_'+n,origin=O(.012)); k.torus((0,0,0),r+.075,.013,'steel',34,8,ax); B=[(i+.5)*2*pi/nd for i in range(nd)]
    for b in B: k.tube([P(r+.075,b,0),P(rd*.72,b+.10,-so*.008),P(rd+.01,b+.10,-so*.03)],.011,'steel',8); k.cyl(P(rd+.02,b+.10,-so*.03),.026,.03,'PLAIN_c08a2a_.5_0',10,ax,.005)
    w=Part('A_hwheel_'+n,origin=O(.075)); w.torus((0,0,0),r,.015,'PLAIN_a3180f_.4_0',34,10,ax); [w.tube([(0,0,0),P(r,b,0)],.010,'PLAIN_a3180f_.4_0',8) for b in(0,2*pi/3,4*pi/3)]; w.cyl(P(0,0,-so*.035),.032,.10,'steel',16,ax,.006); w.cyl(P(r,0,so*.025),.012,.06,'PLAIN_1c1b19_.6_0',10,ax)
    return [k,w]
def softring(n,c,rot,r=.56):
    """soft-capture ring: petals, guide ring and six actuator rods, slides out along its own +Z"""
    q=Part(n,origin=c,rot=rot); R=r+.025; q.torus((0,0,.07),R,.018,'steel',44,8); q.torus((0,0,.035),R,.012,'darkmetal',44,8) # wider than the passage: drawn in, it lies inside the housing
    for i in range(3):
        a=i*2*pi/3+.5+pi/3
        with q.at(math.cos(a)*(R+.004),math.sin(a)*(R+.004),.06,rz=a+pi/2): q.poly([(-.19,0),(.19,0),(.11,.19),(-.11,.19)],'paint#c7a02c',.022,'y',.006); q.box((0,.011,.07),(.14,.03,.02),'steel',.004)
    for i in range(6):
        a=i*pi/3+.15; b=a+(.16 if i%2 else -.16); q.tube([(math.cos(a)*R,math.sin(a)*R,.05),(math.cos(b)*(R+.01),math.sin(b)*(R+.01),-.14)],.011,'steel',8); q.cyl((math.cos(a)*R,math.sin(a)*R,.045),.02,.03,'darkmetal',10)
    return q
def couch(p,c='ribfab#5a4a3c',shell='cabin#8c9087',stick=True,harness=True):
    """acceleration couch facing +Y"""
    p.box((0,.02,.36),(.56,.62,.10),shell,.03,3); p.box((0,.02,.43),(.48,.56,.10),c,.04,4); 
    with p.at(0,-.27,.42,rx=.22): p.box((0,-.06,.42),(.60,.09,.92),shell,.04,4); p.box((0,.02,.36),(.48,.09,.62),c,.04,4); p.box((0,.03,.80),(.32,.10,.24),c,.045,4); [p.box((s*.26,.05,.40),(.06,.15,.56),shell,.025,3) for s in(-1,1)]; [p.box((s*.21,.06,.82),(.05,.16,.26),shell,.02,3) for s in(-1,1)]
    if harness:
        for s in(-1,1): p.tube([(s*.11,-.36,1.02),(s*.115,-.17,.84),(s*.09,-.10,.62),(s*.03,-.02,.50)],.016,'PLAIN_8f2f1c_.8_0',6,smoothn=4); p.tube([(s*.25,-.1,.46),(s*.12,-.02,.51),(s*.03,.0,.505)],.016,'PLAIN_8f2f1c_.8_0',6,smoothn=4)
        p.cyl((0,-.0,.51),.045,.025,'steel',16,bev=.005)
    for s in(-1,1): p.box((s*.34,.12,.60),(.09,.42,.05),shell,.018,3); p.box((s*.34,.05,.44),(.05,.12,.3),shell,.015,2)
    if stick: p.lathe([(.03,0),(.022,.03),(.018,.05),(.024,.09),(.022,.15),(.012,.17)],'rubber',12,c=(.34,.27,.62)); p.box((-.34,.26,.655),(.05,.10,.05),'darkmetal',.012,2); p.box((-.34,.28,.70),(.07,.04,.05),'rubber',.012,3)
    p.box((0,.0,.16),(.36,.5,.3),'darkmetal',.02,2); [p.box((s*.2,.0,.03),(.06,.7,.05),'steel',.01,2) for s in(-1,1)]; p.box((0,.42,.24),(.44,.26,.04),shell,.015,2,rot=(-.7,0,0)); p.colbox((0,-.05,.4),(.62,.7,.75))
def controls(p,x,y,z):
    """side stick and throttle lever of the pilot's couch at x,y,z: the bases go into p, the moving parts are returned"""
    a=(x+.34,y+.27,z+.625); b=(x-.34,y+.25,z+.60)
    with p.at(*a): p.lathe([(.040,-.004),(.040,.004),(.034,.010),(.036,.016),(.029,.022),(.031,.028),(.022,.034)],'rubber',20)
    with p.at(*b): p.box((0,0,.012),(.075,.20,.035),'darkmetal',.008,2); p.box((0,0,.032),(.020,.165,.006),'PLAIN_0c0d0e_.6_0',.001); [p.box((.029,-.07+.035*i,.0305),(.010,.003,.002),'PLAIN_d8cfb8_.5_0') for i in range(5)]
    s=Part('A_stick',origin=a); s.tube([(0,0,.02),(0,0,.05)],.011,'steel',10); s.lathe([(.001,.036),(.017,.036),(.0205,.044),(.0190,.058),(.0225,.075),(.0205,.092),(.0225,.110),(.0205,.128),(.0245,.142),(.0245,.158),(.019,.170),(.001,.174)],'rubber',20)
    with s.at(0,0,.158,rx=-.35): s.box((0,-.004,.006),(.040,.036,.020),'rubber',.007,3); s.cyl((0,-.010,.019),.0060,.010,'steel',10); s.cyl((.012,.006,.017),.0048,.006,'PLAIN_a3180f_.4_0',10); s.cyl((-.012,.006,.017),.0048,.006,'PLAIN_c08a2a_.4_0',10)
    s.box((0,.0235,.128),(.011,.010,.026),'PLAIN_a3180f_.45_0',.003,2); s.box((.0235,.002,.120),(.005,.014,.010),'steel',.001)
    t=Part('A_throt',origin=b); t.box((0,0,.055),(.013,.026,.10),'steel',.003,2); t.box((0,.002,.112),(.082,.034,.030),'rubber',.012,4); t.box((0,-.0155,.112),(.060,.004,.014),'PLAIN_2c2b28_.6_0',.001); t.cyl((.030,-.018,.112),.0050,.006,'PLAIN_3f7a4c_.4_0',10,'y'); t.box((-.043,.004,.112),(.006,.018,.014),'steel',.002)
    return [s,t]
def flightstrip(p,c,rot,foot,name):
    """box of flight controls by the pilot's left hand: a landing gear lever with a wheel for a knob and four toggles, each under its lamp. Pitch .054; the face looks along -Y before rot. Returns the moving parts"""
    R=Euler(rot).to_matrix(); W=lambda q:tuple(V(c)+R@V(q)); X=[-.108+.054*i for i in range(5)]
    with p.at(*c,*rot):
        p.box((0,.030,0),(.298,.058,.150),'darkmetal',.009,3); p.box((0,-.0005,0),(.288,.004,.140),'cabin#4b4c47',.001,1); p.box((0,.064,0),(.20,.03,.10),'cabin#6f746a',.012,2)
        p.box((0,-.0035,.045),(.280,.006,.044),'darkmetal',.002,1); p.box((0,-.0072,.045),(.270,.002,.036),name,0,uvr=(0,0,1,1),face='-y')
        for sx in(-1,1):
            for z in(-.062,.018): p.cyl((sx*.138,-.0032,z),.0036,.0024,'steel',10,'y')
        p.box((X[0],-.0028,-.030),(.020,.0016,.064),'PLAIN_0a0b0b_.7_0',0); [p.box((X[0]+s*.0125,-.0036,-.030),(.004,.004,.070),'steel',.001,1) for s in(-1,1)]
        for i in range(1,5): p.cyl((X[i],-.0045,-.026),.0098,.0050,'steel',6,'y'); p.cyl((X[i],-.0078,-.026),.0068,.0050,'darkmetal',16,'y'); p.box((X[i],-.0030,.004),(.022,.0012,.0022),'PLAIN_d8cfb8_.5_0',0); [p.box((X[i]+s*.0235,-.0030,-.022),(.0014,.0012,.052),'PLAIN_2b2c2a_.7_0',0) for s in(-1,1) if i<4 or s<0]
        for s in(-1,1): p.tube([(X[4]+s*.0165,-.002,-.056),(X[4]+s*.0165,-.026,-.048),(X[4]+s*.0165,-.026,-.004),(X[4]+s*.0165,-.002,.004)],.0022,'PLAIN_a3180f_.45_0',8,smoothn=3) # the last one stops the engines: bars keep a sleeve off it
    A=W((0,.066,-.02)); B=V(foot); p.tube([A,tuple((V(A)*2+B)/3+V((0,.02,.0))),tuple((V(A)+B*2)/3+V((0,.02,.02))),tuple(B)],.016,'darkmetal',12,smoothn=5); p.cyl(tuple(B),.036,.012,'darkmetal',18,'z',.003); [p.cyl((B[0]+.026*math.cos(a),B[1]+.026*math.sin(a),B[2]+.008),.0045,.005,'steel',6) for a in(.6,2.7,4.8)]
    p.tube([W((.08,.058,-.05)),tuple(V(W((.05,.11,-.10)))),tuple((V(A)+B)/2+V((.03,.05,.02))),(B[0]+.05,B[1]+.05,B[2])],.006,'rubber',8,smoothn=5)
    g=Part('A_fs_gear',origin=W((X[0],.014,-.030)),rot=rot); g.box((0,-.036,0),(.0085,.072,.010),'steel',.002,2); g.cyl((0,-.080,0),.0200,.0170,'rubber',28,'x',.0055); g.cyl((0,-.080,0),.0105,.0195,'PLAIN_d9d5c8_.4_0',18,'x',.0015); g.cyl((0,-.080,0),.0036,.0215,'steel',8,'x'); O=[g]
    for i in range(1,5):
        t=Part(f'A_fs_{i}',origin=W((X[i],-.005,-.026)),rot=rot); T_='PLAIN_a3180f_.42_0' if i==4 else 'steel'
        with t.at(rx=pi/2): t.lathe([(.0030,.0),(.0029,.012),(.0042,.024),(.0051,.030),(.0047,.034),(.0006,.0358)],T_,14)
        O.append(t)
    return O
def atlas(p,c,d,u,v,face='+z',rot=(0,0,0),k=(.25,.25)): p.box(c,d,'console',.004,1,rot=rot,uvr=(u*.25+k[0],v*.25+k[1],u*.25,v*.25) if face=='-z' else (u*.25,v*.25,u*.25+k[0],v*.25+k[1]),face=face) # overhead panels read upright for somebody looking up and forward
def scr(p,c,w,h,name,rot=(0,0,0),bez=.02,m='darkmetal'):
    """screen facing -Y before rot"""
    with p.at(*c,*rot): p.box((0,.02,0),(w+bez*2,.04,h+bez*2),m,.01,2); p.box((0,-.003,0),(w,.006,h),name,0,uvr=(0,0,1,1),face='-y'); [p.box((-w/2+(i+.5)*w/6,-.004,-h/2-bez*.55),(w/9,.01,bez*.55),'cabin#6c6a60',.002,1) for i in range(6)]
def nav(p,c,col,s=.05): p.box(c,(s,s*1.8,s),f'EMIT_{col}_12',.01,2)
def handrail(p,a,b,off,m='paint#c7a02c',r=.014): A,B,O=V(a),V(b),V(off); p.tube([A,A+O,B+O,B],r,m,8,smoothn=0)
def strut(p,a,b,r,m='steel',k=8): p.tube([a,b],r,m,k)
