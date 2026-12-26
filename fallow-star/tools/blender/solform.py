"""Shape of the Solstice, shared by the model of her outside (solstice.py) and of her rooms (solrooms.py). x starboard, y bow, z up; metres."""
from craftlib import *
from math import sin,cos,hypot,atan2,sqrt
def mixv(a,b,t): return a+(b-a)*t
def sst(a,b,x): t=min(1.,max(0.,(x-a)/(b-a))); return t*t*(3-2*t)
DY,DR=57.,23.4                  # command disc: centre, radius
NR,CR,AR=9.75,13.,9.75          # neck, core, after body
RY=(22.,-61.); RO,RI,RH=36.,30.5,6.5 # field rings: places, outer and inner radius, half width
TX,TZ,TR=19.,5.15,4.6           # tanks in the side cradles
PODY=[-6.2,-13.2,-20.2,-27.2]    # the four doors in her belly
# ---- canopy: levels z with half width at y 54 and the place of the tip
_Z=[(0.,1.0,8.60,77.6),(.10,1.7,8.50,76.0),(.22,2.5,8.30,73.4),(.36,3.35,7.95,70.2),(.62,5.25,6.75,66.2),(.76,6.15,5.35,63.4),(.87,6.80,3.75,60.6),(.95,7.18,1.90,57.4),(1.,7.30,0.,54.0)]
_T=np.array(_Z); _f=[PchipInterpolator(_T[:,0],_T[:,i]) for i in(1,2,3)]
def lev(t): return tuple(float(f(t)) for f in _f)
TSILL,TBROW=.36,.62; Y0C=54.
def front(s,t,off=0.):
    """canopy ahead of y 54: s -1 (port) .. 1, t level; off inwards"""
    z,W,Y=lev(t); k=sst(.30,.60,t); a=mixv(1.45,2.15,k); b=mixv(1.12,2.0,k); y=(1-abs(s)**a)**(1/b) if abs(s)<1 else 0.
    p=V((W*s,Y0C+(Y-Y0C)*y,z))
    if off:
        e=1e-3; s2=min(.999,max(-.999,s)); d1=V(_fr(min(.9995,s2+e),t))-V(_fr(s2-e,t)); d2=V(_fr(s2,min(.985,t)+e))-V(_fr(s2,max(e,min(.985,t))-e)); n=d1.cross(d2); n=n.normalized() if n.length>1e-12 else V((0,0,1)); n=n if n.dot(p-V((0,54,1)))>0 else -n; p=p-n*off
    return tuple(p)
def _fr(s,t):
    z,W,Y=lev(t); k=sst(.30,.60,t); a=mixv(1.45,2.15,k); b=mixv(1.12,2.0,k); y=(1-abs(s)**a)**(1/b) if abs(s)<1 else 0.
    return (W*s,Y0C+(Y-Y0C)*y,z)
A0=math.asin(1.0/NR)
def back(sd,t,y,off=0.):
    """canopy between the neck (y 36) and y 54, side sd, level t"""
    z,W,_=lev(t); a=A0+(pi/2-A0)*t**.92; k=sst(36.4,54,y); c=(NR*cos(a),NR*sin(a)); X,Z=mixv(c[0],W,k),mixv(c[1],z,k)
    if off: l=hypot(X,Z-.0); X-=X/l*off; Z-=Z/l*off
    return (sd*X,y,Z)
def pane(s,t):
    """is this place of the canopy ahead of y 54 glass?"""
    return TSILL<t<TBROW
def paneb(t,y): # the band runs on aft and ends in a slant
    return TSILL+.012<t<TBROW-.012 and y>50.4+(t-TSILL)/(TBROW-TSILL)*1.7
EYE=((3.05,58.2),(.34,1.),4.35,1.22) # the two upper panes: centre, axis, half length, half width
def eye(x,y,g=0.):
    (cx,cy),(ax,ay),L,Wd=EYE; l=hypot(ax,ay); ax,ay=-ax/l,ay/l; x=abs(x)-cx; y-=cy; u=x*ax+y*ay; v=x*ay-y*ax; u/=L+g; 
    return abs(u)<1 and abs(v)<(Wd+g)*(1-u*u)**1.2*(1.0-.18*u)
# ---- placing things on round bodies
def on(p,y,a,r,x0=0.,z0=0.,rz=0.):
    """local z away from the axis, local y to the bow"""
    class C:
        def __enter__(c): c.a=p.at(x0+r*cos(a),y,z0+r*sin(a),ry=pi/2-a); c.a.__enter__(); c.b=p.at(rz=rz); c.b.__enter__()
        def __exit__(c,*e): c.b.__exit__(*e); c.a.__exit__(*e)
    return C()
def cyls(a0,y0,R,x0=0.,z0=0.,rz=0.):
    """(s along the round, t to the bow, h outwards) -> point"""
    c_,s_=cos(rz),sin(rz)
    def S(s,t,h):
        s,t=s*c_-t*s_,s*s_+t*c_; r=R(y0+t) if callable(R) else R; a=a0-s/r; return(x0+(r+h)*cos(a),y0+t,z0+(r+h)*sin(a))
    return S
def spher(c,R,axis,a0=0.):
    """the same on a ball: s,t from the pole in direction axis"""
    Q=V(axis).to_track_quat('Z','Y').to_matrix(); c=V(c)
    def S(s,t,h): l=hypot(s,t); a=l/R; k=sin(a)/l if l>1e-9 else 0; return tuple(c+Q@V((s*k*(R+h),t*k*(R+h),cos(a)*(R+h))))
    return S
def flatS(M_): return lambda s,t,h:tuple(M_@V((s,t,h)))
def rrect(w,l,r=.1,n=5):
    r=min(r,w/2-1e-3,l/2-1e-3); P=[]
    for cx,cy,a in((w/2-r,l/2-r,0),(-w/2+r,l/2-r,pi/2),(-w/2+r,-l/2+r,pi),(w/2-r,-l/2+r,1.5*pi)): P+=[(cx+r*cos(a+pi/2*i/n),cy+r*sin(a+pi/2*i/n)) for i in range(n+1)]
    return P
def circ(r,n=24): return [(r*cos(2*pi*i/n),r*sin(2*pi*i/n)) for i in range(n)]
def ngon(r,n,a=0): return [(r*cos(a+2*pi*i/n),r*sin(a+2*pi*i/n)) for i in range(n)]
def dense(P,d):
    O=[]
    for i,(x,y) in enumerate(P):
        X,Y=P[(i+1)%len(P)]; n=max(1,int(hypot(X-x,Y-y)/d)); O+=[(x+(X-x)*j/n,y+(Y-y)*j/n) for j in range(n)]
    return O
def patch(p,S,P,m,h=.03,e=.03,k=2,inner=None,sink=0.,d=1.0):
    """plate of outline P on a surface: a slope of width e up to height h, then k steps to the middle. inner: another colour within"""
    P=dense(P,d); n=len(P); cx=sum(a for a,_ in P)/n; cy=sum(b for _,b in P)/n; R=max(hypot(a-cx,b-cy) for a,b in P); K=[(1.,-.01),(1-e/R,h)]+[((1-e/R)*(1-i/k),h) for i in range(1,k+1)]; t=TILE.get(m.split('#')[0],1.); o=(random.random()*5,random.random()*5)
    def f(u,v): i=int(round(u*n))%n; q,z=K[int(round(v*(len(K)-1)))]; return S(cx+(P[i][0]-cx)*q,cy+(P[i][1]-cy)*q,z)
    def uv(u,v): i=int(round(u*n)); i=i%n; q,_=K[int(round(v*(len(K)-1)))]; return((cx+(P[i][0]-cx)*q)/t+o[0],(cy+(P[i][1]-cy)*q)/t+o[1])
    p.grid(f,n,len(K)-1,m,closed_u=False,uvfn=uv,mfn=(lambda u,v:inner if inner and v*(len(K)-1)>1 else m))
def rim(p,S,P,r,m,h=0.,d=.8,k=6): P=dense(P,d); p.tube([S(a,b,h) for a,b in P],r,m,k,closed=True)
def line(p,S,P,r,m,h=0.,k=6): p.tube([S(a,b,h) for a,b in P],r,m,k)
def strip(p,S,w,l,m,h=.012,n=1): p.grid(lambda u,v:S((u-.5)*w,(v-.5)*l,h),max(1,n),max(1,int(l/1.5)),m)
def word(p,S,t,w,hh,h=.02,up=(0,1),nu=8,flip=False):
    """lettering w long, hh high. up = direction of the top of the letters in (s,t)"""
    ux,uy=up; rx,ry=uy,-ux; p.grid(lambda u,v:S(rx*(u-.5)*w+ux*(v-.5)*hh,ry*(u-.5)*w+uy*(v-.5)*hh,h),nu,1,'DECAL_'+t,uvfn=lambda u,v:(u,v))
def truss(p,a,b,w,bays,m='ceram#c9d0d6',r=.085,rd=.05,up=(0,0,1),tri=True):
    """lattice girder of three (or four) chords from a to b"""
    A,B=V(a),V(b); d=(B-A).normalized(); u=(V(up)-d*V(up).dot(d)).normalized(); s=d.cross(u); C=[u*w*.62,-u*w*.38+s*w*.55,-u*w*.38-s*w*.55] if tri else [u*w/2+s*w/2,u*w/2-s*w/2,-u*w/2-s*w/2,-u*w/2+s*w/2]; n=len(C)
    for c in C: p.tube([A+c,B+c],r,m,7)
    for i in range(bays+1):
        q=A+(B-A)*i/bays
        for j in range(n): p.tube([q+C[j],q+C[(j+1)%n]],rd,m,5)
        if i<bays:
            z=A+(B-A)*(i+1)/bays
            for j in range(n): x,y=(C[j],C[(j+1)%n]) if i%2 else (C[(j+1)%n],C[j]); p.tube([q+x,z+y],rd,m,5)
        for c in C: p.box(tuple(q+c),(r*2.9,)*3,'steel',.02,1)
def barrel(p,c,rot=(0,0,0),s=1.):
    """cluster of attitude jets: a white drum with two rows of nozzles and a brass belt"""
    with p.at(*c,*rot,sc=s):
        p.lathe([(.30,-1.32),(.52,-1.32),(.66,-1.24),(.98,-.92),(1.02,-.86),(1.02,-.16),(.97,-.13),(.97,.13),(1.02,.16),(1.02,.86),(.98,.92),(.66,1.24),(.52,1.32),(.30,1.32)],'ceram',28); p.lathe([(.985,-.125),(.985,.125)],'brass',28,cap=False)
        for z in(-.52,.52):
            for i in range(8): a=i*pi/4+(.2 if z>0 else 0); q=(0,pi/2,a); p.lathe([(.205,.0),(.215,.05),(.17,.06),(.13,-.05),(.09,-.12)],'steel',14,c=(1.0*cos(a),1.0*sin(a),z),rot=(0,pi/2,a),cap=False); p.lathe([(.14,-.01),(0,-.015)],'PLAIN_08090b_.7_0',14,c=(1.0*cos(a),1.0*sin(a),z),rot=(0,pi/2,a),cap=False)
        for z in(-1.32,1.32): p.cyl((0,0,z),.22,.10,'darkmetal',14,bev=.02)
