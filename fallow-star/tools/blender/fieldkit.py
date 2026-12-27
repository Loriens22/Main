"""What the small field instruments are made of: bolts, knobs, tripods, little screens, cables, and the forerunner rover. Used by wdprops.py and vdprops.py"""
import os,random
from kit import *
import kit as K_
from math import sin,cos,pi,hypot,atan2,sqrt
reset()
YE='paint#e0ac2c'; BK='PLAIN_17191b_.45_0'; BR='PLAIN_b88a3e_.30_.9'; ST='steel'; DM='darkmetal'; RU='rubber#24272a'; WH='PLAIN_d9dcd8_.42_0'; WP='paint#d9dcd8'; OR='PLAIN_d1622a_.45_0'; GR='PLAIN_4a5054_.5_.3'; GO='foil'; CU='PLAIN_a8623c_.32_.9'
X0={}; NX=[0]
def P_(n,w=4.): x=NX[0]+w/2; NX[0]+=w; X0[n]=x; return Part('V_'+n,origin=(x,0,0))
def bolt(p,c,r=.006,ax='z',m=ST): p.cyl(c,r,r*.9,m,6,ax)
def bolts(p,c,R,n,r=.008,m=ST,a0=0): [bolt(p,(c[0]+R*cos(a),c[1]+R*sin(a),c[2]),r,'z',m) for a in [a0+2*pi*i/n for i in range(n)]]
def knob(p,c,r,h,m=BK,ax='z',n=18):
    p.cyl(c,r,h,m,n,ax,bev=r*.12)
    for i in range(n): a=2*pi*i/n; q=(c[0]+r*cos(a),c[1]+r*sin(a),c[2]) if ax=='z' else ((c[0],c[1]+r*cos(a),c[2]+r*sin(a)) if ax=='x' else (c[0]+r*cos(a),c[1],c[2]+r*sin(a))); p.box(q,(r*.13,r*.13,h*.86) if ax=='z' else ((h*.86,r*.13,r*.13) if ax=='x' else (r*.13,h*.86,r*.13)),m,0,rot=(0,0,a) if ax=='z' else ((a,0,0) if ax=='x' else (0,-a,0)))
def foot(p,c,r=.09,h=.16,spike=True): p.lathe([(0,0),(r,0),(r*1.03,.010),(r*.45,.034),(r*.36,h),(0,h)],GR,20,c=c); bolts(p,(c[0],c[1],c[2]+.018),r*.76,4,.009); (p.lathe([(0,-.22),(.010,-.18),(.016,0),(0,0)],ST,8,c=c) if spike else None)
def tri(p,top,R,z0=.03,a0=pi/2,r=.013,col=YE,zt=None,sp=True):
    for i in range(3):
        a=2*pi*i/3+a0; d=(cos(a),sin(a)); A=(d[0]*.055,d[1]*.055,top); B=(d[0]*R,d[1]*R,z0); f=lambda t:tuple(A[j]+(B[j]-A[j])*t for j in range(3))
        p.box((A[0]*1.1,A[1]*1.1,top-.01),(.05,.05,.05),BR,.006,2,rot=(0,0,a)); p.tube([f(.0),f(.56)],r*1.25,col,12); p.tube([f(.5),f(1)],r,BK,12); p.cyl(f(.56),r*1.9,.045,BR,14,rot=(0,atan2(R-.055,top-z0),a) if False else None); knob(p,tuple(f(.56)[j]+(d[0],d[1],0)[j]*.024 for j in range(3)),.010,.014); p.lathe([(0,0),(.052,0),(.054,.007),(.036,.016),(.014,.04),(0,.04)],RU,18,c=(B[0],B[1],z0-.03))
        if sp: p.tube([(0,0,top*.42),f(.52)],.0055,ST,6)
    if sp: p.cyl((0,0,top*.42),.022,.03,DM,14)
def vis(p,c,w,h,scr,bez=WH,d=.07,ry=0): # little screen box, face to -y
    p.box(c,(w,d,h),bez,.012,3); p.box((c[0],c[1]-d/2-.002,c[2]+h*.03),(w*.84,.005,h*.74),BK,.004,2); p.box((c[0],c[1]-d/2-.0055,c[2]+h*.03),(w*.78,.002,h*.68),scr,0,uvr=(0,0,1,1),face='-y'); [p.cyl((c[0]-w*.3+w*.15*k,c[1]-d/2-.004,c[2]-h*.42),.0055,.007,(OR,ST,ST,ST,ST)[k],10,'y') for k in range(5)]; p.box((c[0],c[1],c[2]+h/2+.008),(w*1.10,d*1.5,.010),YE,.004,2)
def cable(p,pts,r=.008,m=RU,n=6): p.tube(pts,r,m,8,smoothn=n)
def rover(p,label,wp=WP,gr=GR,arm=True,head=True,dish=True):
    """NIMBUS, a six-wheeled forerunner. Faces -y"""
    p.box((0,0,.62),(.86,1.36,.26),wp,.030,3); p.box((0,0,.765),(.92,1.44,.022),gr,.008,2); [p.box((-.34+.17*(i+.5)-.0,-.56+.20*j+.0,.780),(.158,.186,.010),'solar',0,tile=.5) for i in range(4) for j in range(5)]
    for s in(-1,1):
        p.tube([(s*.50,-.62,.40),(s*.50,-.20,.60),(s*.50,.15,.52),(s*.50,.62,.40)],.024,DM,10,smoothn=3); p.cyl((s*.47,-.05,.58),.045,.08,BR,20,'x')
        for y in(-.62,.04,.62):
            c=(s*.60,y,.205); p.lathe([(.0,-.085),(.15,-.085),(.185,-.075),(.198,-.05),(.198,.05),(.185,.075),(.15,.085),(0,.085)],gr,32,rot=(0,pi/2,0),c=c); [p.box((c[0],c[1]+.199*cos(a),c[2]+.199*sin(a)),(.15,.016,.018),BK,.003,1,rot=(a,0,0)) for a in [2*pi*i/20 for i in range(20)]]; [p.tube([(c[0]+s*.088,c[1]+.03*cos(a),c[2]+.03*sin(a)),(c[0]+s*.088,c[1]+.15*cos(a+.5),c[2]+.15*sin(a+.5))],.008,ST,6) for a in [2*pi*i/6 for i in range(6)]]; p.cyl((c[0]+s*.08,c[1],c[2]),.035,.03,OR,16,'x'); p.tube([(s*.50,y*.98 if y!=.04 else .10,.42 if y!=.04 else .53),(s*.56,y,.21)],.020,DM,8)
    p.tube([(-.26,-.52,.78),(-.26,-.52,1.42)],.026,wp,14); p.cyl((-.26,-.52,1.42),.045,.04,BR,18)
    if head: p.box((-.26,-.55,1.52),(.36,.16,.15),wp,.018,3); [(p.lathe([(0,0),(.045,0),(.048,.01),(.048,.06),(.040,.06),(.038,.03),(0,.028)],BK,22,rot=(pi/2,0,0),c=(-.26+q*.09,-.625,1.525)),p.lathe([(0,.030),(.036,.030),(.02,.040),(0,.043)],'GLASS_lens',18,rot=(pi/2,0,0),c=(-.26+q*.09,-.625,1.525))) for q in(-1,1)]
    if arm: p.tube([(.30,-.56,.78),(.34,-.78,.98),(.32,-1.05,.70),(.30,-1.12,.36)],.022,OR,12); [p.cyl(c,.036,.07,BR,18,'x') for c in((.30,-.56,.80),(.34,-.78,.98),(.32,-1.05,.70))]; p.lathe([(0,0),(.05,0),(.055,.02),(.04,.10),(0,.11)],gr,18,c=(.30,-1.12,.26))
    if dish: p.lathe([(0,0),(.20,.03),(.27,.085),(.262,.085),(.18,.035),(0,.010)],wp,32,c=(.26,.46,1.04),cap=False); p.tube([(.26,.46,.78),(.26,.46,1.05)],.014,ST,10); p.tube([(-.34,.60,.78),(-.36,.63,1.34)],.004,ST,6)
    p.box((.0,-.695,.62),(.40,.003,.13),f'DECAL_{label}^',0,uvr=(0,0,1,1),face='-y'); [p.box((s*.432,.25,.63),(.003,.52,.16),f'DECAL_{label}^',0,uvr=(0,0,1,1),face='+x' if s>0 else '-x') for s in(-1,1)]; p.box((.24,-.694,.72),(.05,.004,.02),'EMIT_7df0d0_2',0)
