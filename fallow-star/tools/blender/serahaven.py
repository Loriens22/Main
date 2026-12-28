"""QUIET HAVEN, on the cloud side of Serenara: a round landing deck that stands on a field in the vapour, a terrace with seats, a bridge to the held cloud where the hares live, a berth for the PETREL, posts that hold the cloud.
z = 0 is the top of the deck. y north (towards the door).   python serahaven.py [noexp] [shot VIEW ...]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from seradeck_kit import *
IV='PLAIN_efe8da_.42_0'; IV2='ceram#e9e0cf'; GOLD='PLAIN_c9a566_.28_.9'; FLO='satin#cfc6b4'; TEAK='planks#c79a6c'; VAN='EMIT_ffe7c4_4'; VAN2='EMIT_bfe6ff_4'; CUS='cloth#8b83b8'; CUS2='cloth#e3b9a6'; LEAFM='PLAIN_7fa08a_.6_0_leaf'
RD=14.5
def ring(p,ra,rb,z,m,n=96,k=2,up=True,a0=0,a1=2*pi):
    c=len(p.bm.faces); p.grid(lambda u,v:((ra+(rb-ra)*u)*cos(a0+(a1-a0)*v),(ra+(rb-ra)*u)*sin(a0+(a1-a0)*v),z),k,n+1,m,smooth=False,flip=not up,tile=2.); p.bm.faces.ensure_lookup_table(); F=p.bm.faces.layers.int.get('fix')
    for i in range(c,len(p.bm.faces)): p.bm.faces[i][F]=1
def arcrail(p,R,a0,a1,z,h=1.05,m=IV):
    """a rail of glass between slim posts that lean outwards, with a warm line of light under the hand"""
    n=max(2,round((a1-a0)*R/1.5)); f=lambda a,o,k:((R+o)*cos(a),(R+o)*sin(a),z+k); A=[a0+(a1-a0)*i/n for i in range(n+1)]; B=[a0+(a1-a0)*i/(n*4) for i in range(n*4+1)]
    p.tube([f(a,.16,h) for a in B],.030,GOLD,10); p.tube([f(a,.145,h-.045) for a in B],.010,VAN,6); p.tube([f(a,.02,.06) for a in B],.020,m,8)
    for a in A: p.tube([f(a,0,-.02),f(a,.03,.3),f(a,.16,h)],.022,m,10,smoothn=2); p.lathe([(0,0),(.055,0),(.05,.02),(0,.025)],GOLD,14,c=f(a,0,0))
    for a,b in zip(A,A[1:]): p.grid(lambda u,v:f(a+(b-a)*(.04+.92*u),.03+.115*v,.10+(h-.20)*v),3,3,'GLASS_clear',smooth=False); m_=(a+b)/2; p.colbox(((R+.08)*cos(m_),(R+.08)*sin(m_),z+h/2),(.10,(b-a)*(R+.1)+.03,h),(0,0,m_))
def petal(p,a,R,L_,W,z,dr):
    """vanes that reach out below the deck and stand on the field; the light in them breathes"""
    def f(u,v,o=0.): w=W*(sin(pi*min(1,.18+v*.82))**.8)*(u-.5); r_=R+L_*v; y=w; zz=z-dr*v*v+.35*sin(pi*v)*(1-(2*u-1)**2)*.6+o; return (r_*cos(a)-y*sin(a),r_*sin(a)+y*cos(a),zz)
    c=len(p.bm.faces); p.grid(lambda u,v:f(u,v,.05),13,21,IV,flip=False,tile=3); p.grid(lambda u,v:f(u,v,-.05),13,21,IV2,flip=True,tile=3); p.tube([f(0,i/20) for i in range(21)]+[f(1,1-i/20) for i in range(21)],.055,GOLD,8)
    for u in(.2,.35,.5,.65,.8): p.tube([f(u,.06+.86*i/16,-.075) for i in range(17)],.022,VAN2,6)
    for u in(.27,.73): p.tube([f(u,.05+.85*i/16,.07) for i in range(17)],.012,GOLD,6)
def deck():
    p=P0('Q_deck'); OP=(3.45,4.4) # the way out to the terrace, south-west … angles in the plan
    ring(p,.01,3.0,0,IV2,k=4); ring(p,3.0,3.35,.004,GOLD); ring(p,3.35,8.6,0,FLO,k=6,n=144); ring(p,8.6,8.85,.004,GOLD,n=144); ring(p,8.85,RD,0,TEAK,k=6,n=192)
    for i in range(96): a=2*pi*i/96; q=lambda r_:(r_*cos(a),r_*sin(a),.002); p.box((11.7*cos(a),11.7*sin(a),.003),(5.7,.018,.004),BK,0,rot=(0,0,a))
    for i in range(12): a=2*pi*i/12+pi/12; p.box((6.*cos(a),6.*sin(a),.004),(5.2,.03,.004),GOLD,0,rot=(0,0,a))
    for i in range(36): a=2*pi*i/36; x,y=9.35*cos(a),9.35*sin(a); p.lathe([(0,0),(.10,0),(.095,.012),(.06,.022),(0,.024)],GOLD,18,c=(x,y,0)); p.lathe([(0,.022),(.05,.022),(.04,.030),(0,.032)],VAN if i%3 else VAN2,14,c=(x,y,0))
    for s in(-1,1): p.box((s*.72,0,.005),(.22,2.4,.004),GOLD,0)
    p.box((0,0,.005),(1.3,.22,.004),GOLD,0)
    # edge: a lip, a soft roll, and the hull below like a shallow bowl
    p.lathe([(RD-.02,0),(RD+.16,.02),(RD+.30,-.06),(RD+.36,-.22),(RD+.24,-.42),(RD-.3,-.62),(11.,-1.35),(6.5,-2.1),(3.2,-2.45)],IV,144,cap=False); p.lathe([(3.2,-2.45),(3.0,-2.9),(1.6,-3.5),(0,-3.7)],GOLD,72,cap=False); p.torus((0,0,-.22),RD+.37,.028,VAN,144,8); p.torus((0,0,-1.36),11.05,.05,GOLD,120,8); p.torus((0,0,-2.42),3.4,.08,VAN2,80,10)
    for i in range(18): a=2*pi*i/18; p.tube([(r_*cos(a),r_*sin(a),z_) for r_,z_ in((RD-.2,-.60),(11.,-1.38),(6.5,-2.14),(3.3,-2.50))],.05,IV2,8)
    for i in range(9): petal(p,2*pi*i/9+.17,10.4,9.5,4.6,-1.55,2.4)
    for i in range(16): a=2*pi*(i+.5)/16; p.colbox((RD*.5*cos(a),RD*.5*sin(a),-.2),(RD,RD*.40,.4),(0,0,a))
    arcrail(p,RD-.12,pi*.5+.10,pi*1.12,0); arcrail(p,RD-.12,pi*1.39,pi*1.86,0); arcrail(p,RD-.12,pi*2-.17+.35,pi*2.5-.10,0)
    return p
def terrace():
    """two steps down to a crescent of wood under a sail of cloth: benches, a table, a telescope, cups"""
    p=P0('Q_terrace'); a0,a1=pi*1.02,pi*1.49; z=-.48; RI,RO=RD+.1,RD+7.2
    for k in range(3): ring(p,RD-.3+k*.55,RD+.3+k*.55,-.02-.16*k if k<3 else z,TEAK,n=40,k=2,a0=pi*1.13,a1=pi*1.38); ring(p,RD+.24+k*.55,RD+.27+k*.55,-.015-.16*k,GOLD,n=40,k=2,a0=pi*1.13,a1=pi*1.38)
    for k in range(3): m=pi*1.255; L_=(RD+k*.55)*pi*.25; [p.colbox(((RD+.0+k*.55)*cos(m+(j-2)*.157),(RD+.0+k*.55)*sin(m+(j-2)*.157),-.16*k-.12),(.62,L_/5+.12,.2),(0,0,m+(j-2)*.157)) for j in range(5)]
    ring(p,RI+1.3,RO,z,TEAK,n=120,k=6,a0=a0,a1=a1); [p.box(((RI+4.2)*cos(a),(RI+4.2)*sin(a),z+.002),(5.6,.015,.004),BK,0,rot=(0,0,a)) for a in [a0+(a1-a0)*(i+.5)/46 for i in range(46)]]
    n=60; P=[(RO,0),(RO+.18,.03),(RO+.26,-.10),(RO+.16,-.28),(RO-1.2,-.55),(RI+1.2,-.60)]
    for (r0,h0),(r1,h1) in zip(P,P[1:]): c=len(p.bm.faces); p.grid(lambda u,v:((r0+(r1-r0)*v)*cos(a0+(a1-a0)*u),(r0+(r1-r0)*v)*sin(a0+(a1-a0)*u),z+h0+(h1-h0)*v),n+1,3,IV)
    for a in(a0,a1): p.tube([((RI+1.2+(RO-RI-1.2)*i/8)*cos(a),(RI+1.2+(RO-RI-1.2)*i/8)*sin(a),z-.06) for i in range(9)],.10,IV,12)
    p.tube([((RO+.24)*cos(a0+(a1-a0)*i/60),(RO+.24)*sin(a0+(a1-a0)*i/60),z-.12) for i in range(61)],.022,VAN,8)
    for j in range(12): a=a0+(a1-a0)*(j+.5)/12; p.colbox(((RI+4.2)*cos(a),(RI+4.2)*sin(a),z-.14),(6.3,(a1-a0)*RO/12+.12,.28),(0,0,a))
    arcrail(p,RO-.10,a0,a1,z)
    for a in(a0,a1): 
        q=lambda t,k:((RI+1.2+(RO-RI-1.3)*t)*cos(a),(RI+1.2+(RO-RI-1.3)*t)*sin(a),z+k); p.tube([q(0,1.05),q(1,1.05)],.03,GOLD,10); [p.tube([q(t,0),q(t,1.05)],.022,IV,10) for t in(0,.25,.5,.75,1)]; p.tube([q(0,.55),q(1,.55)],.010,GOLD,8); c=q(.5,.55); p.colbox(c,(RO-RI-1.2,.10,1.1),(0,0,a))
    # benches that follow the curve, low tables, lamps
    for m,w in((pi*1.10,.17),(pi*1.255,.20),(pi*1.41,.17)):
        r_=RO-1.25; g=lambda u,v,z_,ri,rr:((ri+rr*v)*cos(m+(u-.5)*2*w),(ri+rr*v)*sin(m+(u-.5)*2*w),z_)
        p.grid(lambda u,v:(*g(u,v,0,r_-.05,.82)[:2],z+.45-.04*(2*v-1)**6-.03*(2*u-1)**12),33,9,CUS); p.grid(lambda u,v:g(u,0,z+.40*v,r_-.03,0),33,3,TEAK,smooth=False); p.grid(lambda u,v:(*g(u,0,0,r_+.76+.20*v,0)[:2],z+.42+.46*v),33,9,CUS); p.grid(lambda u,v:(*g(u,0,0,r_+.98+.0*v,0)[:2],z+.02+.86*v),33,3,IV); p.tube([(*g(u/32,0,0,r_+.97,0)[:2],z+.89) for u in range(33)],.035,GOLD,10)
        for k in range(3): u=.2+.3*k; x,y,_=g(u,.72,0,r_,.82); p.box((x,y,z+.62),(.16,.44,.42),CUS2 if k%2 else IV,.07,4,rot=(0,.25,m+(u-.5)*2*w))
        for j in range(5): a=m+(j-2)*.4*w; p.colbox(((r_+.42)*cos(a),(r_+.42)*sin(a),z+.24),(.95,2*w*r_/5+.04,.48),(0,0,a)); p.colbox(((r_+.92)*cos(a),(r_+.92)*sin(a),z+.6),(.16,2*w*r_/5+.04,.7),(0,0,a))
        x,y=(r_-1.25)*cos(m),(r_-1.25)*sin(m); p.lathe([(.30,0),(.10,.05),(.07,.30),(.46,.40),(.50,.415),(.50,.44),(0,.44)],TEAK,40,c=(x,y,z)); p.colbox((x,y,z+.22),(.75,.75,.44)); [p.lathe([(0,0),(.035,0),(.045,.07),(.041,.07),(.032,.008),(0,.008)],c,18,c=(x+dx,y+dy,z+.44)) for dx,dy,c in((.15,.1,IV),(-.16,.05,CUS2))]; p.lathe([(0,0),(.06,0),(.075,.06),(.05,.13),(.022,.15),(0,.16)],GOLD,24,c=(x,y-.16,z+.44))
    for a in(pi*1.045,pi*1.18,pi*1.33,pi*1.465): x,y=(RO-.45)*cos(a),(RO-.45)*sin(a); p.tube([(x,y,z),(x,y,z+2.2),(x*.985,y*.985,z+2.5)],.030,GOLD,10,smoothn=3); p.lathe([(0,.10),(.07,.09),(.14,0),(.13,-.01),(0,.06)],IV,24,c=(x*.985,y*.985,z+2.42)); p.lathe([(0,0),(.05,.01),(.06,.05),(0,.07)],VAN,18,c=(x*.985,y*.985,z+2.39))
    # the sail that gives shade: three corners, two of them on masts
    A=[((RI+1.5)*cos(pi*1.09),(RI+1.5)*sin(pi*1.09),z+4.3),((RI+1.5)*cos(pi*1.42),(RI+1.5)*sin(pi*1.42),z+4.3),((RO+.2)*cos(pi*1.255),(RO+.2)*sin(pi*1.255),z+3.2)]
    for k,(x,y,h) in enumerate(A): p.tube([(x,y,z),(x,y,h+.25)],.055,IV,14); p.colbox((x,y,z+1.5),(.14,.14,3.)); p.lathe([(0,0),(.05,.02),(.06,.08),(0,.12)],VAN,16,c=(x,y,h+.26))
    def sail(u,v): b0,b1,b2=(1-u)*(1-v),u*(1-v),v; s_=b0*b1*4+b1*b2*4+b0*b2*4; cx=sum(q[0] for q in A)/3; cy=sum(q[1] for q in A)/3; x=b0*A[0][0]+b1*A[1][0]+b2*A[2][0]; y=b0*A[0][1]+b1*A[1][1]+b2*A[2][1]; pull=.10*s_*(1-min(b0,b1,b2)*3); return (x+(cx-x)*pull,y+(cy-y)*pull,b0*A[0][2]+b1*A[1][2]+b2*A[2][2]-.30*s_*.8)
    p.grid(sail,33,25,'cloth#efe6d6'); p.grid(lambda u,v:(sail(u,v)[0],sail(u,v)[1],sail(u,v)[2]-.012),33,25,'cloth#efe6d6',flip=True)
    # plants in bowls: they drink the mist
    R=random.Random(6)
    for a,r_,h in((pi*1.04,RI+2.,.9),(pi*1.47,RI+2.,1.1),(pi*1.17,RO-.8,.7),(pi*1.34,RO-.8,.75)):
        x,y=r_*cos(a),r_*sin(a); p.lathe([(0,0),(.20,0),(.36,.22),(.38,.32),(.34,.32),(.30,.25),(0,.25)],IV2,36,c=(x,y,z)); p.cyl((x,y,z+.26),.31,.02,'dirt',24); p.colbox((x,y,z+.2),(.6,.6,.4))
        for i in range(22): b=i*2.39996; l=h*(.45+.6*R.random()); w=.035+.02*R.random(); d=.05+.20*sqrt(i/22); p.grid(lambda u,v:(x+cos(b)*(d+l*.45*v**1.7)-sin(b)*w*(2*u-1)*sin(pi*(.08+.92*v))**.7,y+sin(b)*(d+l*.45*v**1.7)+cos(b)*w*(2*u-1)*sin(pi*(.08+.92*v))**.7,z+.27+l*(v-.38*v**3)),4,9,LEAFM)
    return p
def scope():
    p=P0('Q_scope',((RD+5.9)*cos(pi*1.30),(RD+5.9)*sin(pi*1.30),-.48)); tri(p,1.18,.42,z0=.02,col=IV,sp=False); p.cyl((0,0,1.22),.05,.10,GOLD,20); p.lathe([(0,-.42),(.030,-.42),(.034,-.30),(.045,-.28),(.045,.10),(.060,.12),(.066,.50),(.060,.50),(0,.46)],IV,28,'y',c=(0,0,1.34)); [p.torus((0,y,1.34),.050 if y<.1 else .066,.007,GOLD,28,8,'y') for y in(-.28,-.02,.12,.49)]; p.colbox((0,0,.7),(.5,.5,1.4)); return p
def bridge():
    """from the deck down to the held cloud: a ramp of slats that ends in the vapour"""
    p=P0('Q_bridge'); a=pi*1.93; u=(cos(a),sin(a)); s=(-u[1],u[0]); L_=9.; n=54
    q=lambda t,o,k=0:(u[0]*(RD-.05+L_*t)+s[0]*o,u[1]*(RD-.05+L_*t)+s[1]*o,-.02-1.50*(t*t*(3-2*t))+k)
    for i in range(n): t=(i+.5)/n; b=q(t,0,-.02); sl=atan2(q(t+.01,0)[2]-q(t-.01,0)[2],L_*.02); p.box(b,(L_/n-.02,2.1,.035),TEAK,.006,rot=(0,-sl,a))
    for k in(-1,1): p.tube([q(i/24,k*1.08,-.06) for i in range(25)],.055,IV,10); p.tube([q(i/24,k*1.12,1.0) for i in range(25)],.026,GOLD,10); p.tube([q(i/24,k*1.105,.955) for i in range(25)],.009,VAN,6); [p.tube([q(i/8,k*1.08,-.06),q(i/8,k*1.12,1.0)],.020,IV,8) for i in range(9)]
    for i in range(9): t=(i+.5)/9; sl=atan2(q(t+.05,0)[2]-q(t-.05,0)[2],L_*.1); p.colbox(q(t,0,-.12),(L_/9+.10,2.2,.20),(0,-sl,a)); [p.colbox(q(t,k*1.12,.5),(L_/9+.05,.08,1.05),(0,-sl,a)) for k in(-1,1)]
    for k in(-1,1): e=q(1.0,k*1.12,0); p.lathe([(0,-.2),(.09,-.2),(.08,1.15),(.11,1.2),(.09,1.42),(0,1.46)],IV,24,c=e); p.lathe([(.082,1.0),(.09,1.04),(.09,1.14),(.082,1.18)],VAN,24,c=e,cap=False)
    return p
def berth():
    """two arms that take the PETREL between them, with a step to her rail"""
    p=P0('Q_berth'); y0=RD-.1
    for k in(-1,1):
        x=k*2.55; p.box((x,y0+9.4,-.10),(1.15,19.,.16),IV,.06,3); p.box((x,y0+9.4,.0),(1.02,18.8,.03),TEAK,.006); [p.box((x,y0+.3+j*.4,.017),(1.0,.014,.004),BK,0) for j in range(47)]; p.box((x-k*.60,y0+9.4,-.12),(.10,18.6,.16),'rubber#c9c2b2',.04,3); p.tube([(x+k*.60,y0+.1,-.05),(x+k*.60,y0+18.8,-.05)],.022,VAN,8); p.colbox((x,y0+9.4,-.12),(1.2,19.,.28))
        rail(p,[(x+k*.52,y0+.3),(x+k*.52,y0+18.7),(x-k*.45,y0+18.7)],.0,kick=False,col=IV,step=2.)
        for j in range(4): p.at(x-k*.30,y0+2.5+j*4.6,.02); p.box((0,0,.01),(.12,.26,.02),GOLD,.006); p.tube([(0,-.18,.13),(0,-.05,.11),(0,.05,.11),(0,.18,.13)],.022,GOLD,10,smoothn=2); [p.tube([(0,q,.01),(0,q,.11)],.02,GOLD,8) for q in(-.05,.05)]; p.at()
        for j in range(3): yy=y0+4+j*6; [p.tube([(x,yy,-.18),(x-k*.5*w,yy+w*.6,-1.6)],.05,IV2,10) for w in(-1,1)]
        p.lathe([(0,0),(.07,0),(.06,1.5),(.10,1.56),(.09,1.78),(0,1.82)],IV,24,c=(x,y0+18.4,0)); p.lathe([(.065,1.35),(.075,1.39),(.075,1.48),(.065,1.52)],GRNL if k<0 else REDL,24,c=(x,y0+18.4,0),cap=False)
    p.box((0,y0+.55,-.02),(4.2,1.3,.05),TEAK,.006); p.colbox((0,y0+.55,-.10),(4.2,1.3,.18)); lifering(p,(-3.07,y0+4,.62)); return p
def post():
    """a post that holds the cloud: where these stand one can walk on the vapour"""
    p=P0('Q_post',(70,0,0)); p.lathe([(0,-1.2),(.05,-1.1),(.16,-.3),(.13,.0),(.07,.35),(.055,1.6),(.075,1.75),(.075,2.05),(.03,2.2),(0,2.22)],IV,28); p.lathe([(.074,1.78),(.084,1.82),(.084,1.98),(.074,2.02)],VAN,28,cap=False); [p.torus((0,0,z),q,.012,GOLD,28,8) for z,q in((.35,.074),(1.6,.06),(0.,.134))]
    for i in range(3): a=2*pi*i/3; p.grid(lambda u,v:((.10+.62*v)*cos(a)-(u-.5)*.30*sin(pi*(.1+.9*v))*sin(a),(.10+.62*v)*sin(a)+(u-.5)*.30*sin(pi*(.1+.9*v))*cos(a),.06-.10*v*v),7,11,IV); p.tube([((.12+.55*j/8)*cos(a),(.12+.55*j/8)*sin(a),.075-.08*(j/8)**2) for j in range(9)],.010,VAN2,6)
    return p
def pavilion():
    """a small lookout further out: a ring one sits in and looks at the light"""
    p=P0('Q_look',(90,0,0)); ring(p,.01,3.4,0,TEAK,k=5,n=72); p.lathe([(3.38,0),(3.55,.02),(3.62,-.10),(3.4,-.30),(1.8,-.75),(0,-.95)],IV,72,cap=False); p.torus((0,0,-.10),3.63,.02,VAN,72,8)
    for i in range(8): a=2*pi*(i+.5)/8; p.colbox((1.7*cos(a),1.7*sin(a),-.15),(3.5,1.55,.3),(0,0,a))
    for i in range(7):
        a=2*pi*i/7+.45; p.tube([(3.2*cos(a),3.2*sin(a),0),(3.35*cos(a),3.35*sin(a),1.5),(2.2*cos(a),2.2*sin(a),2.75),(.5*cos(a),.5*sin(a),3.05)],.05,IV,12,smoothn=5); p.tube([(3.12*cos(a),3.12*sin(a),.1),(3.27*cos(a),3.27*sin(a),1.5),(2.15*cos(a),2.15*sin(a),2.68)],.010,VAN,6,smoothn=5)
        if i!=5: c=a+pi/7; f=lambda u,v,z_:((2.35+.55*v)*cos(c+(u-.5)*.80),(2.35+.55*v)*sin(c+(u-.5)*.80),z_); p.grid(lambda u,v:(*f(u,v,0)[:2],.44-.04*(2*v-1)**6),17,7,CUS); p.grid(lambda u,v:f(u,0,.42*v),17,3,TEAK,smooth=False); p.colbox((2.62*cos(c),2.62*sin(c),.22),(.55,2.1,.44),(0,0,c)); p.tube([(3.22*cos(c+(j/8-.5)*.88),3.22*sin(c+(j/8-.5)*.88),1.0) for j in range(9)],.022,GOLD,8); p.colbox((3.25*cos(c),3.25*sin(c),.55),(.10,2.7,1.1),(0,0,c))
    p.torus((0,0,3.05),.52,.05,GOLD,40,10); return p
deck(); terrace(); scope(); bridge(); berth(); post(); pavilion()
VIEW=dict(all=((-34,-34,20),(-2,2,-1),32),terr=((-6,-9,2.4),(-13,-19,.2),22),berth=((12,30,7),(0,18,-1),28),under=((-26,-14,-9),(0,0,-1),26),bench=((-9.5,-13.5,1.4),(-15,-21,.2),20),post=((68,-3,1.8),(70,0,.9),30),look=((83,-6,3),(90,0,1.),30))
finish(dict(Q_post='COL_post',Q_look='COL_look'),'Q_','COL_haven'); shoot(VIEW,'qh',False,(.75,.68,.80))
if not arg('noexp'): bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('COL')],16,1.8); export('serahaven')
