"""Things people have about them, and machines that turn up in several rooms of the Solstice"""
from solkit import *
def mug(p,c,m='PLAIN_c8622a_.4_0',rz=0):
    with p.at(*c,rz=rz): p.lathe([(0,.004),(.036,.004),(.040,0),(.043,.012),(.043,.092),(.039,.094),(.038,.016),(0,.014)],m,16); p.torus((.055,0,.050),.024,.006,m,12,5,'y'); p.lathe([(.0375,.075),(0,.075)],'PLAIN_2a1810_.2_0',14,cap=False)
def books(p,c,n=5,rz=0,seed=1,h=.21):
    r=random.Random(seed); x=0
    with p.at(*c,rz=rz):
        for i in range(n): w=r.uniform(.018,.045); q=h*r.uniform(.8,1.08); p.box((x+w/2,0,q/2),(w,r.uniform(.13,.16),q),r.choice(['PLAIN_7d2f22_.7_0','PLAIN_2f4a5c_.7_0','PLAIN_5d6b3a_.7_0','PLAIN_b89a5a_.7_0','PLAIN_3a3440_.7_0','PLAIN_c9bfa8_.75_0']),.003,1,rot=(0,r.uniform(-.03,.03),0)); x+=w+.002
def paper(p,c,rz=0,n=3,seed=2):
    r=random.Random(seed); [p.box((c[0]+r.uniform(-.02,.02),c[1]+r.uniform(-.02,.02),c[2]+.0015*(i+1)),(.21,.297,.0012),'PLAIN_e6e1d2_.8_0',0,rot=(0,0,rz+r.uniform(-.15,.15))) for i in range(n)]
def photo(p,c,w,h,k,rz=0,rx=0,m='wood'):
    """framed picture on a wall frame (y towards the wall)"""
    with p.at(*c,rz=rz,rx=rx): [p.box(q,d,m,.003,1) for q,d in(((0,0,h/2+.008),(w+.032,.018,.016)),((0,0,-h/2-.008),(w+.032,.018,.016)),((w/2+.008,0,0),(.016,.018,h)),((-w/2-.008,0,0),(.016,.018,h)))]; p.box((0,.002,0),(w,.006,h),'SCR_photo_'+k,0,uvr=(0,0,1,1),face='-y')
def blanket(p,x0,x1,y0,y1,z,m,seed=1,drop=.16,h=.035,nu=26,nv=34):
    """thrown over a bed: folds, and a hem hanging down one side"""
    r=random.Random(seed); K=[(r.uniform(2,9),r.uniform(2,9),r.uniform(0,6),r.uniform(.4,1)) for _ in range(6)]
    def f(u,v):
        x=x0-.0+(x1-x0+drop)*u; y=y0+(y1-y0)*v; w=sum(a*sin(k*x*2.2+l*y*1.4+o) for k,l,o,a in K)/3.2; zz=z+h*(.55+.45*w)*(1-.6*abs(2*v-1)**6)
        if x>x1: d=x-x1; zz=z+h*.4-d*1.0; x=x1+.02+.014*sin(y*19+w*3)+d*.10
        return (x,y+.012*w,zz)
    p.grid(f,nu,nv,m,tile=.6)
def pillow(p,c,w=.55,d=.34,h=.13,m='cloth#d8d6cf',rz=0):
    with p.at(*c,rz=rz):
        def f(u,v): a,b=2*u-1,2*v-1; q=(max(0,1-abs(a)**4)*max(0,1-abs(b)**4))**.45; return (a*w/2*(1-.06*(1-abs(b))),b*d/2*(1-.06*(1-abs(a))),h*.5+h*.5*q+.006*sin(a*9+b*5)*q)
        p.grid(f,12,10,m,tile=.5); p.grid(lambda u,v:(lambda q:(q[0],q[1],h-q[2]*1.0 if 0 else h*.5-(q[2]-h*.5)*.9))(f(u,v)),12,10,m,tile=.5,flip=True)
def screwtop(p,c,r,h,m,cap=CK): p.lathe([(0,0),(r,.0),(r,h*.78),(r*.55,h*.88),(r*.5,h)],m,14,c=c); p.cyl((c[0],c[1],c[2]+h),r*.58,h*.12,cap,12)
def leafy(p,c,r,n=9,m='PLAIN_4f7f35_.55_0',seed=1,h=.16,curl=.7,k=5):
    """a head of leaves"""
    q=random.Random(seed)
    for i in range(n):
        a=i*2.39996+q.uniform(-.2,.2); t=.35+.65*(i/n); L=r*(1.15-.45*(1-t)); el=mixv(1.25,.25,t); wd=L*.34
        def f(u,v,a=a,el=el,L=L,wd=wd): s=v; w=wd*sin(pi*min(1,s*.92+.06))**.7*(2*u-1); rr=L*s*cos(el*(1-curl*.4*s)); z=L*s*sin(el*(1-curl*s))*1.0+abs(2*u-1)**2*wd*.35+.004*sin(s*17+u*9); return (c[0]+rr*cos(a)-w*sin(a),c[1]+rr*sin(a)+w*cos(a),c[2]+z)
        p.grid(f,2,k,m); p.grid(f,2,k,m,flip=True)
def stalks(p,c,w,d,n,h,m='PLAIN_a99a4a_.6_0',seed=1,ear=True):
    q=random.Random(seed)
    for i in range(n):
        x,y=c[0]+q.uniform(-w/2,w/2),c[1]+q.uniform(-d/2,d/2); H=h*q.uniform(.8,1.1); a,b=q.uniform(-.05,.05),q.uniform(-.05,.05); p.tube([(x,y,c[2]),(x+a*.4,y+b*.4,c[2]+H*.6),(x+a*1.4,y+b*1.4,c[2]+H)],.0028,m,3,cap=False)
        if ear: p.lathe([(0,0),(.007,.012),(.008,.04),(.004,.075),(0,.09)],m,5,c=(x+a*1.4,y+b*1.4,c[2]+H-.01),rot=(b*3,a*3,0))
def vegbox(p,c,w,d,kind,seed=1): # growing trough with its crop
    r=random.Random(seed); p.box((c[0],c[1],c[2]+.05),(w,d,.10),WG,.012,1); p.box((c[0],c[1],c[2]+.096),(w-.05,d-.05,.012),'soil',0); z=c[2]+.10
    n=max(2,int(w/.27))
    for i in range(n):
        x=c[0]-w/2+w*(i+.5)/n
        for s in((-1,1) if d>.42 else (0,)):
            y=c[1]+s*d*.24+r.uniform(-.01,.01); q=(x+r.uniform(-.02,.02),y,z)
            if kind==0: leafy(p,q,r.uniform(.12,.15),8,r.choice(['PLAIN_4f8a35_.5_0','PLAIN_6a9a3a_.5_0','PLAIN_3f7440_.5_0']),i*7+seed,k=3)
            elif kind==1: leafy(p,q,r.uniform(.11,.14),8,r.choice(['PLAIN_6a2a3a_.5_0','PLAIN_7a3a44_.5_0','PLAIN_4a5a35_.5_0']),i*5+seed,k=3)
            elif kind==2: stalks(p,q,.18,.18,9,.34,r.choice(['PLAIN_9aa04a_.6_0','PLAIN_7f9a45_.6_0']),i+seed)
            else: # beans on strings with fruit
                p.tube([(q[0]+.02*sin(k*2),q[1]+.02*cos(k*2),z+.09*k) for k in range(6)],.005,'PLAIN_4a6a30_.6_0',4); [leafy(p,(q[0]+.02*sin(k*2),q[1]+.02*cos(k*2),z+.09*k),.085,3,'PLAIN_4f7f35_.55_0',k+i,k=3) for k in(1,2,3,4)]; [p.lathe([(0,-.02),(.016,-.012),(.019,.0),(.014,.013),(0,.018)],r.choice(['PLAIN_b8281a_.25_0','PLAIN_c8701a_.25_0','PLAIN_8a9a2a_.3_0']),9,c=(q[0]+.045*cos(k*2.3),q[1]+.045*sin(k*2.3),z+.09*k-.02)) for k in(2,3,4,5)]
def tank(p,c,r,h,m,axis='z',bands=2,lab=None):
    p.lathe([(0,0),(r*.6,.02),(r*.92,.08),(r,.16),(r,h-.16),(r*.92,h-.08),(r*.6,h-.02),(0,h)],m,24,axis,c=c)
    for i in range(bands): p.lathe([(r+.004,-.02),(r+.012,-.02),(r+.012,.02),(r+.004,.02)],'steel',24,axis,c=(c[0]+(h*(i+1)/(bands+1) if axis=='x' else 0),c[1]+(h*(i+1)/(bands+1) if axis=='y' else 0),c[2]+(h*(i+1)/(bands+1) if axis=='z' else 0)),cap=False)
def gauge(p,c,r=.055,rot=(0,0,0)):
    with p.at(*c,rx=rot[0],ry=rot[1],rz=rot[2]): p.cyl((0,0,0),r,.035,CH,18,'y',.005); p.cyl((0,-.019,0),r*.86,.003,'PLAIN_e8e4d8_.5_0',18,'y'); p.box((r*.2,-.022,r*.2),(.004,.002,r*.8),REDP,0,rot=(0,.8,0))
def wheel(p,c,r=.09,m=REDP,axis='y'): p.torus(c,r,r*.11,m,20,6,axis); p.cyl(c,r*.2,r*.4,'steel',10,axis); [p.box(c,((r*1.9,r*.12,r*.16) if axis=='y' else (r*.12,r*1.9,r*.16) if axis=='x' else (r*1.9,r*.16,r*.12)),m,0,rot=((0,a,0) if axis=='y' else (a,0,0) if axis=='x' else (0,0,a))) for a in(0,pi/3,2*pi/3)]
def rack(p,x0,x1,d,h,n=4,z=0.,m='PLAIN_4a5058_.45_0',back=False):
    """steel shelving against a wall frame"""
    for x in(x0+.02,x1-.02): [p.box((x,y,z+h/2),(.04,.04,h),m,.004,1) for y in(-.03,-d+.03)]; [p.box((x,-d/2,z+h*k),(.02,d-.06,.02),m,0) for k in(.02,.98)]
    zs=[z+.12+(h-.16)*i/(n-1) for i in range(n)]
    for q in zs: p.box(((x0+x1)/2,-d/2,q),(x1-x0-.06,d-.02,.022),m,.003,1); p.box(((x0+x1)/2,-d+.005,q+.018),(x1-x0-.08,.012,.055),ORG if q==zs[-1] else 'steel',.002,1)
    return zs
def sweater(p,c,w=.34,m='knit#7d4a3a',n=3):
    for i in range(n): p.box((c[0]+.01*i,c[1],c[2]+.03+.055*i),(w,.26,.052),[m,'knit#4a5a66','knit#8a7a58'][i%3],.022,2)
