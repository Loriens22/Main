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
def atlas(p,c,d,u,v,face='+z',rot=(0,0,0),k=(.25,.25)): p.box(c,d,'console',.004,1,rot=rot,uvr=(u*.25,v*.25,u*.25+k[0],v*.25+k[1]),face=face)
def scr(p,c,w,h,name,rot=(0,0,0),bez=.02,m='darkmetal'):
    """screen facing -Y before rot"""
    with p.at(*c,*rot): p.box((0,.02,0),(w+bez*2,.04,h+bez*2),m,.01,2); p.box((0,-.003,0),(w,.006,h),name,0,uvr=(0,0,1,1),face='-y'); [p.box((-w/2+(i+.5)*w/6,-.004,-h/2-bez*.55),(w/9,.01,bez*.55),'cabin#6c6a60',.002,1) for i in range(6)]
def nav(p,c,col,s=.05): p.box(c,(s,s*1.8,s),f'EMIT_{col}_12',.01,2)
def handrail(p,a,b,off,m='paint#c7a02c',r=.014): A,B,O=V(a),V(b),V(off); p.tube([A,A+O,B+O,B],r,m,8,smoothn=0)
def strut(p,a,b,r,m='steel',k=8): p.tube([a,b],r,m,k)
