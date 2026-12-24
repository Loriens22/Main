"""What the later rooms of the House are made with: mouldings, lettering, folded cloth, books. Used by rooms1.py to rooms5.py"""
from bigkit import *
from mathutils import Matrix
for k in TILE: TILE[k]*=2.6
WD='wood#6b4a30@s2'; WD2='wood#8a6440@s1'; WDK='wood#3a281c@s2'; WR='wood#5a2c1c@s1'; CI='castiron@s2'; BR='brass@s1'; GD='PLAIN_c89a3a_.32_.7'; BK='PLAIN_100d0c_.95_0'; IV='slip#e6dcc4@s1'; DK='darkmetal@s2'; NP='newsprint@s1'; PG='PLAIN_d9caa0_.9_0'; ST='steel@s1'; EN='enamel@s1'
rg=random.Random(5)
_lathe=Part.lathe
def _round(s,prof,m,n=24,axis='z',c=(0,0,0),rot=None,smooth=True,cap=True,a0=0,a1=2*pi,**k):
    # five points that mean a ball are made into one that looks like a ball
    if len(prof)==5 and prof[0][0]==0 and prof[4][0]==0 and prof[2][0]>=.9 and prof[2][0]>=max(q[0] for q in prof) and prof[0][1]<prof[2][1]<prof[4][1] and smooth and abs(a1-a0-2*pi)<1e-6:
        r,z,lo,hi=prof[2][0],prof[2][1],prof[0][1],prof[4][1]; N=8 if r<2 else 12; prof=[(r*math.sin(t) if 0<i<N else 0,z-(z-lo)*math.cos(t) if t<pi/2 else z-(hi-z)*math.cos(t)) for i,t in((i,i*pi/N) for i in range(N+1))]; n=max(n,16 if r<2 else 24)
    return _lathe(s,prof,m,n,axis,c,rot,smooth,cap,a0,a1,**k)
Part.lathe=_round
def face4(p,q,m,uv=((0,0),(1,0),(1,1),(0,1))):
    T=p.stack[-1]; f=p.bm.faces.new([p.bm.verts.new(T@V(x)) for x in q]); f.material_index=p.mi(m); [l.__getitem__(p.uv).__setattr__('uv',u) for l,u in zip(f.loops,uv)]
def word(p,t,c,w,h,axis='y',m='DECAL_'): # lettering, facing -y (or up); a ~ at the end makes it dark
    x,y,z=c
    if axis=='y': face4(p,[(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],m+t)
    else: face4(p,[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],m+t)
def rail(p,q,prof,m): # a moulding: a profile (out, up) run round a path in x,z facing -y
    n=len(q)
    def f(u,v):
        i=min(int(v*n),n-1); t=v*n-i; a,b,c,d=[V((*q[(i+j)%n],0)) for j in(-1,0,1,2)]; d1=(c-b).normalized(); n0=(((b-a).normalized()+d1)*.5); n1=((d1+(d-c).normalized())*.5); k0=1/max(.5,n0.length); k1=1/max(.5,n1.length); w0=V((n0.y,-n0.x,0)).normalized()*k0; w1=V((n1.y,-n1.x,0)).normalized()*k1; k=u*(len(prof)-1); j=min(int(k),len(prof)-2); g=k-j; o=prof[j][0]*(1-g)+prof[j+1][0]*g; h=prof[j][1]*(1-g)+prof[j+1][1]*g; P_=(b+w0*o)*(1-t)+(c+w1*o)*t; return(P_.x,-h,P_.y)
    p.grid(f,(len(prof)-1)*2,n*2,m,smooth=True)
def cloth(p,f,nu,nv,m,th=.12,flip=False,**k): p.grid(f,nu,nv,m,flip=flip,**k); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-th))(f(u,v)),nu,nv,m,flip=not flip,**k)
def sheet2(p,f,nu,nv,m,m2=None,off=.06,fl=False,**k): # both sides of something thin and upright: the back is pushed off along the normal
    p.grid(f,nu,nv,m,flip=fl,**k); off=-off if fl else off
    def g(u,v): e=1e-3; a=V(f(u,v)); du=V(f(min(1,u+e),v))-V(f(max(0,u-e),v)); dv=V(f(u,min(1,v+e)))-V(f(u,max(0,v-e))); n=du.cross(dv); return tuple(a-(n.normalized()*off if n.length>1e-12 else V((0,0,0))))
    p.grid(g,nu,nv,m2 or m,flip=not fl,**k)
def sg(x,y,z,a,b_,ra,rb): a=np.array(a,float); b_=np.array(b_,float); d=b_-a; t_=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/(d@d),0,1); return np.sqrt((x-a[0]-d[0]*t_)**2+(y-a[1]-d[1]*t_)**2+(z-a[2]-d[2]*t_)**2)-(ra+(rb-ra)*t_)
def rot2(a,b,t): return a*np.cos(t)-b*np.sin(t),a*np.sin(t)+b*np.cos(t)
COV=['leather#6a2420','leather#1f4030','leather#2c3452','leather#7a5226','linen#8a7844','leather#262423','linen#50625e','leather#4a2238']
def book(p,x,z,w,h,d,lean=0,m=None,fine=1,y0=0,seed=0): # standing, spine to -y; x its left foot. Rounded back, five raised cords, gilt lines, a block of leaves that sits back from the boards
    m=m or COV[seed%len(COV)]; b=w*.10; c=h*.022
    with p.at(x+w/2,y0,z,ry=lean):
        V_=[(0,0),(.115,0),(.13,.05),(.15,.05),(.165,0),(.315,0),(.33,.05),(.35,.05),(.365,0),(.64,0),(.655,.05),(.675,.05),(.69,0),(.84,0),(.855,.05),(.875,.05),(.89,0),(1,0)] if fine==2 else [(0,0),(.14,0),(.16,.06),(.18,0),(.80,0),(.82,.06),(.84,0),(1,0)] if fine else [(0,0),(1,0)]; nv=len(V_)-1
        def sp(u,v): k=min(nv-1,int(v*nv+1e-6)); t=v*nv-k; zz=V_[k][0]*(1-t)+V_[k+1][0]*t; o=V_[k][1]*(1-t)+V_[k+1][1]*t; a=(u-.5)*2; return(a*(w/2+o*w*.6),-(w*.16+o*w)*(1-a*a)-o*w*.4,zz*h)
        p.grid(sp,4 if fine else 2,nv,m,smooth=False)
        for s in(-1,1): p.box((s*(w/2-b/2),d/2,h/2),(b,d,h),m)
        p.box((0,d*.49,h/2),(w-2*b+.01,d*.95,h-2*c),PG)
        if fine:
            for zz in((.045,.955) if fine==1 else (.03,.06,.94,.97,.25,.5,.765)): p.grid(lambda u,v:(lambda q:(q[0]*1.002,q[1]-.012*w,h*(zz+(v-.5)*.008)))(sp(u,.0)),4,1,GD,smooth=False)
        if fine==2: p.grid(lambda u,v:(lambda q:(q[0]*.9,q[1]-.012*w,h*(.45+(v-.5)*.13)))(sp(.08+.84*u,0)),4,1,'leather#8a2a1c' if 'a2420' not in m else BK,smooth=False)
def lying(p,x,y,z,w,h,d,rz=0,m=None,seed=0): # a book on its side; z its underside
    with p.at(x,y,z,rz=rz): 
        with p.at(-h/2,-d/2,w/2,ry=pi/2): book(p,-w/2,0,w,h,d,0,m,1,0,seed)
def leaf(p,c,s,rz=0,curl=.2,seed=0,m=NP): # one loose page
    cu=lambda u,v:(lambda x,y:(x*math.cos(rz)-y*math.sin(rz)+c[0],x*math.sin(rz)+y*math.cos(rz)+c[1],c[2]+.05+s*curl*(abs(u-.5)*2)**3*(.4+.6*v)+s*.03*math.sin(v*5+seed)))((u-.5)*s*.72,(v-.5)*s); sheet2(p,cu,8,6,m,PG,.03)
