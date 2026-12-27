"""Maps of the four Asterion planets, painted as 3D noise on the sphere like gen.py but half as fine again.
python asterion.py [name ...]   (python asterion.py look: orthographic previews into $LOOK)"""
import sys, os, numpy as np
import gen as G
from gen import ss, col, ramp, mix, fbm as _f, n3
from PIL import Image
from multiprocessing import Pool
W,H=3072,1536
lon=(np.arange(W)+.5)/W*2*np.pi-np.pi; lat=np.pi/2-(np.arange(H)+.5)/H*np.pi; LO,LA=np.meshgrid(lon,lat); P=np.stack([np.cos(LA)*np.cos(LO),np.sin(LA),np.cos(LA)*np.sin(LO)]).astype(np.float32)
G.W,G.H,G.P,G.LA,G.LO=W,H,P,LA,LO
fbm=lambda f,o=6,s=0,g=.5,p=None,ridge=False: _f(f,o,s,g,P if p is None else p,ridge)
v3=lambda f,o,s,p=None: np.stack([fbm(f,o,s+i*13,.5,p)-.5 for i in range(3)])
def save(n,a,q=80): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f'{G.OUT}/{n}.webp',quality=q,method=5); print(n,os.path.getsize(f'{G.OUT}/{n}.webp')//1024,'KB')
def lyravia():
    # latitude lines drawn out by currents: slow long waves, then eddies that only live where two bands rub against each other
    s=P*np.array([1,4.2,1])[:,None,None]; w=P+.10*v3(1.6,3,901)*np.array([.4,1,.4])[:,None,None]; w=w+.030*v3(3.2,5,921,s)*np.array([.6,1.4,.6])[:,None,None]
    y=np.degrees(np.arcsin(np.clip(w[1]/np.linalg.norm(w,axis=0),-1,1)))
    # the eye over the pole is an agate, not a disc: its rings have corners
    pol=ss(48,74,y); a=np.arctan2(P[2]+.035,P[0]-.02); y=y+pol*(.75*np.sin(a*5+.6)+.42*np.sin(a*8+2.1)+.16*np.sin(a*13+4)+1.8*(fbm(5,4,941)-.5))
    B=[(-90,'0d3a37'),(-76,'11504a'),(-68,'c9b9dc'),(-61,'0f4d48'),(-52,'14605a'),(-48,'b8a3d6'),(-44,'c6b9e8'),(-41,'2b7f7b'),(-33,'0f5f5c'),(-25,'15706b'),(-18,'3f9a94'),(-13,'c5a4c4'),(-9,'d9c9e4'),(-5,'bcd9e6'),(0,'d6ccea'),(4,'e8e6f2'),(6.5,'b7cfa6'),(9,'a3c98a'),(13,'b6d398'),(16.5,'8fb596'),(18.4,'6d3f5e'),(19.7,'7e4468'),(21,'a3b6a6'),(24,'c9b8d4'),(30,'d6b7d0'),(35,'bfcfc6'),(40,'cdbfdc'),(46,'a7cfc6'),(51,'c9d6d8'),(56,'9cc3bb'),(60,'d4cfe0'),(63.5,'2c7568'),(66,'0c4a40'),(71,'0a5647'),(73.5,'5fae74'),(75.5,'cfe3ae'),(77.5,'86bd86'),(79.5,'e2ecc8'),(81.5,'a8cc8c'),(84,'e6efd0'),(86.5,'c3dc9a'),(90,'eef3dc')]
    x=np.array([b[0] for b in B]); C=np.array([col(b[1]) for b in B]); R=np.stack([np.interp(y,x,C[:,i]) for i in range(3)],-1).astype(np.float32)
    # threads: hundreds of thin lines of one drop of colour each, bent by the same currents
    r=np.random.default_rng(5); yy=y+1.6*(fbm(4,5,961,.55,s)-.5)
    for n,k,am in((420,1,.045),(1100,2,.065),(2600,3,.065)):
        t=np.interp(yy+90+k*.7*(fbm(9*k,4,970+k,.5,s)-.5),np.linspace(0,180,n),r.normal(size=n)); q=np.interp(yy+90,np.linspace(0,180,n//3),r.random(n//3)); T=np.stack([np.interp(q,[0,.25,.5,.75,1],c) for c in((.82,1.16,.78,1.12,.9),(1.12,.92,1.10,.95,1.05),(.98,1.16,1.02,.84,1.16))],-1)
        R*=(1+am*t)[...,None]*(1+(T-1)*.26)
    # marbling at the seams between bands
    e=np.zeros_like(y)
    for l,wd in((18.6,4),(5,3.5),(-10,7),(-22,8),(-42,4),(-64,6),(64,4),(46,6)): e+=np.exp(-((y-l)/wd)**2)
    m=fbm(7,6,981,.56,P*np.array([1,2.3,1])[:,None,None]+.55*v3(4,4,991,s)); f=np.clip(1-np.abs(m*2-1)*7,0,1)**1.5
    R=mix(R,np.array([.88,.76,.90],np.float32),f*np.clip(e+.25,0,1)*.50); m2=fbm(5,6,1021,.56,P*np.array([1,2,1])[:,None,None]+.6*v3(3,4,1031,s)); R=mix(R,np.array([.05,.34,.33],np.float32),ss(.55,.68,m2)*ss(-6,-14,y)*ss(-60,-40,y)*.75); R=mix(R,np.array([.93,.62,.74],np.float32),ss(.56,.70,1-m2)*np.exp(-((y+12)/8)**2)*.55)
    # white ovals riding the edges
    for lo,la,rx in((20,4.4,.050),(95,18.6,.030),(140,4.8,.034),(-70,-41,.040),(-160,5.2,.028),(60,-9,.030),(-20,46,.026)):
        d=((LO-np.radians(lo)+np.pi)%(2*np.pi)-np.pi)*np.cos(LA)/rx; h=(LA-np.radians(la))/(rx*.62); q=np.hypot(d,h); sp=.5+.5*np.sin(np.arctan2(h,d)+q*8); R=mix(R,np.stack([.80+.16*sp,.90+.06*sp,.88+.08*sp],-1),ss(1.05,.6,q)*.85); R*=(1-.28*np.exp(-((q-1.15)/.18)**2))[...,None]
    R=np.clip(R,0,1); g=R.mean(-1,keepdims=True); R=g+(R-g)*1.04; save('lyravia',R*.94)
def cindervale():
    b=fbm(1.5,8,1101,.56,G.P+.9*v3(1.4,5,1111)); r=fbm(5,7,1121,.56,None,True); A=ramp(ss(.30,.72,b),[(0,'060a18'),(.35,'0c1531'),(.62,'16244a'),(.85,'25375f'),(1,'364a72')])
    A=G.shade(A,b*3+r*1.2,1.5); pl=ss(.60,.70,fbm(2.6,6,1131,.5,P+.5*v3(2,4,1141))); A=mix(A,col('04060f'),pl*.8) # glass flats
    s=P*np.array([1,1.9,1])[:,None,None]; w=P+.55*v3(1.7,5,1151,s); c=fbm(2.6,8,1161,.60,w*np.array([1,1.8,1])[:,None,None]); c2=fbm(8,6,1171,.58,w*np.array([1,2.6,1])[:,None,None]); cv=.10*np.sin(LA*2+.4)**2+.30*ss(.85,1.35,np.abs(LA)); d=ss(.55-cv,.80-cv,c*.72+c2*.28+.06*np.sin(LO+3*LA))
    curl=np.clip(1-np.abs(fbm(3.2,7,1181,.58,P+.9*v3(2.2,5,1191))*2-1)*5.5,0,1)**1.6; d=np.clip(d+curl*.34*ss(.40,.62,c),0,1); A=mix(A,col('b9c8e0')*(.62+.5*c2)[...,None],d*.80); save('cindervale',A)
def carried(steps,dt,seed,cyc=(),f=1.35,k=4):
    """where the air over each place came from: points carried backwards along a flow without sources, slowly and on a coarse grid, then made fine again"""
    w,h=W//k,H//k; lo=(np.arange(w)+.5)/w*2*np.pi-np.pi; la=np.pi/2-(np.arange(h)+.5)/h*np.pi; lo,la=np.meshgrid(lo,la); q=np.stack([np.cos(la)*np.cos(lo),np.sin(la),np.cos(la)*np.sin(lo)]).astype(np.float32); e=.02
    C=[(np.array([np.cos(np.radians(b))*np.cos(np.radians(a)),np.sin(np.radians(b)),np.cos(np.radians(b))*np.sin(np.radians(a))],np.float32),r,m) for a,b,r,m in cyc]
    def psi(p):
        v=fbm(f,4,seed,.52,p*np.array([1,1.5,1],np.float32)[:,None,None])*1.0-.16*np.sin(p[1]*5.2+.6)
        for c,r,m in C: v=v+m*np.exp(-((p-c[:,None,None])**2).sum(0)/(r*r))
        return v
    for _ in range(steps):
        a=psi(q); g=np.stack([psi(q+e*np.eye(3,dtype=np.float32)[i][:,None,None])-a for i in range(3)])/e; q=q-dt*np.cross(q,g,axis=0); q/=np.linalg.norm(q,axis=0)
    from scipy import ndimage as ndi
    pad=np.concatenate([q[:,:,-4:],q,q[:,:,:4]],2); yy=np.clip((np.arange(H)+.5)/k-.5,0,h-1); xx=(np.arange(W)+.5)/k-.5+4; Y,X=np.meshgrid(yy,xx,indexing='ij'); o=np.stack([ndi.map_coordinates(c,[Y,X],order=3,mode='nearest') for c in pad]).astype(np.float32); return o/np.linalg.norm(o,axis=0)
def verdantis():
    # everything on this world is drawn out by wet winds and tides: mats of floating growth and cloud wound into long strands, the sea blue between them
    q=carried(15,.021,1201,((40,18,.42,.34),(-75,-28,.50,-.36),(150,40,.30,.26),(-150,-12,.34,.30),(95,-46,.34,-.28),(-20,52,.26,-.24)))
    wl=.050*v3(7,5,1205)+.020*v3(26,4,1206); q=q+wl; a=q*np.array([1,1.3,1],np.float32)[:,None,None]; h=fbm(2.0,8,1211,.57,a); st=fbm(6.5,7,1221,.60,q+.05*v3(5,3,1225,q)); rd=fbm(9,6,1231,.60,q,True); tex=fbm(30,5,1241,.60,q*.45+P*.55)
    x=h*.72+st*.28; land=ss(.462,.562,x+.06*(tex-.5)); deep=ss(.30,.50,x)
    sea=ramp(deep,[(0,'031c34'),(.35,'06406f'),(.7,'0f6fae'),(1,'2f9ec6')]); sea=sea*(1+.35*(rd-.35)*ss(.2,.8,deep))[...,None]
    dark=fbm(1.25,5,1251,.5,q); L=ramp(ss(.26,.74,st*.55+dark*.45),[(0,'10302d'),(.25,'1f4a3f'),(.5,'4c6a4a'),(.72,'8b9560'),(.88,'c0b980'),(1,'ece2b4')])
    # ripples across the strands, like sand or wool: what makes the mats look thick
    t=fbm(46,3,1261,.55,P*.7+q*.3); L=G.shade(L*(.52+.96*tex)[...,None],x*6+st*2.0+tex*1.6+t*1.3,1.9); A=mix(sea,L,land)
    c=fbm(3.0,8,1271,.62,q+.10*v3(3,4,1275,q)); fl=np.clip(1-np.abs(fbm(4.4,7,1281,.60,q)*2-1)*4.6,0,1)**1.4; d=np.clip(ss(.56,.78,c*.8+tex*.2)*.95+fl*.55*ss(.44,.62,c),0,1); C=mix(col('8fae86'),col('f4ecc6'),ss(.35,.75,tex*.6+c*.4)); C=G.shade(C*(.58+.72*tex)[...,None],d*1.6+tex*1.6+t*1.3,1.9); A=mix(A,C,d*.85)
    v=fbm(1.7,7,1291,.58,q*.6+P*.4); v=ss(.50,.80,v*.8+tex*.2); A=mix(A,mix(col('7fa58c'),col('dfe4c4'),tex),v*.50) # soft veils over all of it, not wound up
    g=A.mean(-1,keepdims=True); A=np.clip(g+(A-g)*1.10,0,1); save('verdantis',A,72)
def nivalith():
    b=fbm(1.7,8,1301,.55,P+.5*v3(1.6,4,1311)); r=fbm(4,8,1321,.58,P+.12*v3(3,4,1325),True); h,br=G.craters(90,.02,.26,1331,1.6,0); A=ramp(ss(.28,.74,b),[(0,'2c2a58'),(.30,'5d609a'),(.55,'9aa4cc'),(.8,'c9d3e8'),(1,'eef1fa')])
    A=G.shade(A,b*3+r*2.0+h*1.6,1.7); k=ss(.66,.80,fbm(2.2,6,1341,.55,P+.5*v3(2.4,4,1345))); A=mix(A,col('15132f'),k*.82) # obsidian country
    for f,s,wd in((2.0,1351,.020),(4.3,1361,.016),(9,1371,.014)): q=np.abs(fbm(f,5,s,.5,P+.25*v3(f*1.6,3,s+5))-.5); A=mix(A,col('3b3f86'),ss(wd,wd*.2,q)*.6)
    gl=ss(.60,.74,fbm(3.1,7,1381,.55)); A=mix(A,col('f7f7ff'),gl*.55); yb=P*np.array([1,3.4,1])[:,None,None]; w=P+.5*v3(2,5,1391,yb); c=fbm(2.2,8,1395,.60,w*np.array([1,3.0,1])[:,None,None]); belt=np.exp(-((np.degrees(LA)-24)/9)**2)+np.exp(-((np.degrees(LA)+31)/8)**2)+.25; A=mix(A,col('eceef8')*(.8+.35*c)[...,None],ss(.46,.72,c)*np.clip(belt,0,1)*.78); save('nivalith',A)
ALL=dict(lyravia=lyravia,cindervale=cindervale,verdantis=verdantis,nivalith=nivalith)
def run(n): ALL[n]()
if __name__=='__main__':
    L=[a for a in sys.argv[1:] if a in ALL] or list(ALL)
    if 'look' not in sys.argv:
        with Pool(min(4,len(L))) as p: p.map(run,L)
    N=560; yy,xx=np.mgrid[1:-1:N*1j,-1:1:N*1j]; m=xx**2+yy**2<1; z=np.sqrt(np.clip(1-xx**2-yy**2,0,1)); out=[]
    for n in L:
        im=np.asarray(Image.open(f'{G.OUT}/{n}.webp').convert('RGB'))/255.; t=np.radians({'lyravia':52}.get(n,15)); y=yy*np.cos(t)+z*np.sin(t); zz=z*np.cos(t)-yy*np.sin(t); la=np.arcsin(np.clip(y,-1,1)); lo=np.arctan2(xx,zz)+.6
        if n=='lyravia': y,xx2=yy*np.cos(.0)+0,xx; a=1.0; X=xx*np.cos(a)+yy*np.sin(a); Y=-xx*np.sin(a)+yy*np.cos(a); y=Y*np.cos(.55)+z*np.sin(.55); zz=z*np.cos(.55)-Y*np.sin(.55); la=np.arcsin(np.clip(y,-1,1)); lo=np.arctan2(X,zz)
        c=im[np.clip(((np.pi/2-la)/np.pi*im.shape[0]).astype(int),0,im.shape[0]-1),((lo/(2*np.pi)+.5)%1*im.shape[1]).astype(int)%im.shape[1]]; sh=np.clip(xx*-.45+yy*.45+z*.77,0,1)**.7; out.append(c*(sh*m)[...,None])
    Image.fromarray((np.clip(np.hstack(out),0,1)*255).astype(np.uint8)).save(os.environ.get('LOOK','/tmp')+'/asterion.jpg',quality=92)
